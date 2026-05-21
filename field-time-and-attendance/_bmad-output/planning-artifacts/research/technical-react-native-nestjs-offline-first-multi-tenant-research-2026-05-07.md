---
stepsCompleted: ["discovery", "framework-research", "architecture-research", "deployment-research"]
inputDocuments: []
workflowType: 'research'
research_type: 'technical'
research_topic: 'React Native + NestJS Offline-First Multi-Tenant SaaS Architecture'
research_goals: 'Validate technical approach for field-time-and-attendance mobile app with offline-first sync, multi-tenant support, and production-ready deployment'
user_name: 'Nadeeshandevon'
date: '2026-05-07'
web_research_enabled: true
source_verification: true
---

# Research Report: Technical Architecture for Field-Time-and-Attendance SaaS

**Date:** 2026-05-07
**Author:** Nadeeshandevon
**Research Type:** Technical
**Topic:** React Native + NestJS Offline-First Multi-Tenant SaaS Architecture

---

## Executive Summary

Your chosen tech stack—**React Native frontend** with **NestJS/PostgreSQL backend** in containerized deployment—is a validated, production-proven approach for mobile SaaS applications. The research confirms:

✅ React Native 0.84+ (New Architecture) is production-ready with closed performance gaps  
✅ Offline-first patterns with SQLite/WatermelonDB are mature and battle-tested  
✅ NestJS multi-tenancy via schema-based or row-level security (RLS) is well-documented  
✅ Docker containerization of NestJS is a standard practice with proven patterns  
✅ PostgreSQL handles multi-tenant data isolation effectively  

The main architectural decisions ahead are: **(1) SQLite vs WatermelonDB for mobile sync**, **(2) schema-based vs RLS for tenant isolation**, and **(3) sync conflict resolution strategy**.

---

## 1. React Native + iPad Support

### Key Findings

**Performance & Architecture:**
- React Native's new Fabric and TurboModules architecture (stable in 0.84+) has eliminated the JavaScript bridge bottleneck
- Performance gap with native development for standard business apps is effectively closed
- iPad support requires responsive design from day one, not an afterthought

**State Management & Code Organization:**
- **Zustand** recommended for global state (lightweight, TypeScript-friendly, ~2KB)
- **React Query** for server state, caching, and sync coordination
- Break UI into small, self-contained reusable components with single responsibility

**Navigation:**
- **React Navigation 7.x** is the standard for type-safe navigation with TypeScript
- Supports customizable stack, tab, and drawer navigators for both iOS and Android

**Platform-Specific Design Considerations:**
- iOS users expect swipe-back navigation; Android users expect back button
- Follow Human Interface Guidelines for iOS, Material Design for Android
- Design responsive layouts that work on both phones and iPad screens

**Security Best Practices:**
- Never use AsyncStorage for sensitive data (JWTs, API keys)
- Use **react-native-keychain** for platform-specific secure storage (iOS Keychain / Android Keystore)
- Master native module integration for platform-specific features

**Recommendation:** Use TypeScript throughout—it prevents countless debugging hours and provides superior developer experience.

---

## 2. Offline-First Architecture & Sync

### Database Options for Mobile

Three main solutions emerged from research:

| Solution | Best For | Trade-offs |
|----------|----------|-----------|
| **SQLite** (native) | Simple offline-first needs | Manual sync implementation required |
| **WatermelonDB** | Large datasets (50k+ records), complex sync | Higher learning curve, more opinionated |
| **TinyBase** | Lightweight, reactive apps | Smaller ecosystem, newer |

**Recommendation for your use case:** **WatermelonDB** is ideal for field workers with potentially thousands of time records. It offers:
- Fast cold starts (single-file read vs multiple AsyncStorage lookups)
- Built for production at scale (proven in shipping apps)
- Built-in sync adapters
- Excellent performance with large datasets

### Sync Architecture Pattern

The proven pattern is:

1. **All mutations write to local SQLite first** (optimistic updates)
2. **Background process syncs changes** when connectivity available
3. **Conflict resolution** uses timestamps + CRDTs for surgical merges
4. **Tombstones** for soft deletes (never truly delete, mark deleted instead)

### Real-Time Sync Implementation

**When connectivity returns:**
- Use **background synchronization** (iOS Background Tasks, Android WorkManager)
- Implement proper queue management with persistent sync operations
- Check network AND battery before syncing
- Handle conflicts intelligently with CRDT or last-write-wins strategies

**Key Pattern:** Treat every local change as a durable event (outbox pattern). Server merges must be deterministic to guarantee no data loss.

**Libraries to Consider:**
- **react-native-sync** — Two-way sync between Realm/SQLite and PostgreSQL
- **Replicache** — Modern offline-first sync framework
- **Automerge** + SQLite — For advanced CRDT-based conflict resolution

---

## 3. NestJS Multi-Tenant Architecture

### Multi-Tenancy Models

You have three approaches for tenant data isolation:

| Model | Data Isolation | Complexity | Best For |
|-------|---|---|---|
| **Shared Database, Shared Schema** | Row-level | Low | Small teams, high tenant counts (1000s) |
| **Shared Database, Separate Schemas** | Schema-level | Medium | Dozens of mid-market tenants |
| **Separate Databases** | Database-level | High | Few high-value enterprise tenants |

### Recommended Approach: Schema-Based Multi-Tenancy

For a SaaS targeting ground-level workers across multiple companies:

**Architecture:**
- One PostgreSQL database with multiple schemas (one per tenant)
- TypeORM with dynamic schema switching per request
- NestJS guard validates user → tenant relationship before schema switch

**Implementation Pattern:**
```
1. Request arrives with tenant identifier (from JWT or request header)
2. NestJS guard validates user belongs to this tenant
3. TypeORM connection switches to tenant's schema
4. All queries run against isolated schema
5. Data isolation is database-level (strongest)
```

**TypeORM Integration:**
- TypeORM works seamlessly with NestJS
- Auto-generate migrations per tenant schema using TypeORM's CLI
- Schema synchronization during tenant onboarding

**Alternative: Row-Level Security (RLS)**
If you expect 100s-1000s of tenants, PostgreSQL's Row-Level Security is more scalable:
- One table per entity, RLS policies filter by tenant_id
- Lower operational overhead than schema management
- Requires careful policy design to prevent data leaks

**Recommendation:** Start with **schema-based** for simpler isolation semantics. If you outgrow it (100+ schemas), migrate to RLS.

---

## 4. Containerized Deployment (NestJS + PostgreSQL)

### NestJS Docker Best Practices

**Multi-Stage Builds:** Essential for production
```
Stage 1: Build environment (npm install, tsc compilation)
Stage 2: Runtime environment (only production node_modules + compiled JS)
```

**Image Optimization:**
- Use `node:20-alpine` (not Debian-based)
- Run `npm prune --production` to strip dev dependencies
- Typical optimized image: 150-200MB

**Security Hardening:**
- Run as non-root user (drop capabilities)
- Set `NODE_ENV=production` to disable debug features
- Run filesystem read-only where possible
- Add health checks and graceful shutdown

**Layer Caching:**
- Copy `package.json` BEFORE source code
- Docker caches npm install when only code changes

**NestJS 11 Features:**
- ConsoleLogger supports JSON-formatted logs natively
- Perfect for CloudWatch Insights, DataDog (essential for containerized apps)

**Docker Compose for Local Development:**
- Include health checks, restart policies, environment variables
- Database connectivity for testing multi-tenancy locally

### PostgreSQL in Docker

**Backup Strategies for Multi-Tenant Data:**

1. **Three-Copy Rule:** Original + local backup + off-site backup
2. **Two Storage Types:** Local disk + cloud storage
3. **Off-Site Copy:** Protect against physical disasters
4. **Encryption:** Always encrypt backups, especially in cloud

**Tenant Data Considerations:**
- **Silo Model** (separate DB per tenant): Easy per-tenant backup/restore
- **Pool Model** (shared DB, shared schema): Complex—requires data segregation during backup
- **Hybrid Model** (shared DB, separate schemas): Moderate complexity

**Recommendation for your case (shared DB, schema-based):**
- Use `pg_dump` with `--schema` flag for per-tenant backups
- Automated daily backups to encrypted cloud storage
- Test restore procedures monthly

---

## 5. Sync Conflict Resolution Strategy

### CRDT vs Last-Write-Wins

**CRDTs (Conflict-free Replicated Data Types):**
- Guarantees no conflicts, auto-merges changes
- Works well for collaborative data (like shared documents)
- Overhead: requires special data structures

**Last-Write-Wins (LWW):**
- Simple: timestamp-based resolution
- Works well for time tracking (newer time entry always wins)
- Risk: can lose data if multiple devices submit simultaneously

**Recommendation for time-tracking app:** **Last-Write-Wins with server timestamp** is ideal
- Field workers likely don't collaborate on the same time entry
- Server-side timestamp prevents client clock skew issues
- Simple implementation reduces bugs

---

## 6. Complete Technology Stack Summary

| Layer | Technology | Rationale |
|-------|---|---|
| **Mobile Frontend** | React Native 0.84+ (New Architecture) | Cross-platform (iOS/Android/iPad), production-ready performance |
| **Mobile Storage** | WatermelonDB + SQLite | Offline-first, scales to 50k+ records, built-in sync |
| **State Management** | Zustand + React Query | Lightweight, TypeScript-friendly, great sync handling |
| **Backend API** | NestJS 11+ | Enterprise-grade framework, strong multi-tenant support |
| **Database** | PostgreSQL 15+ | Reliable, schema support, RLS for scaling |
| **Multi-Tenancy** | Schema-based (TypeORM) | Strong isolation, clean implementation, scales to dozens of tenants |
| **Sync Strategy** | Outbox pattern + LWW | Reliable, simple conflict resolution, proven pattern |
| **Deployment** | Docker + Docker Compose | Container-native, multi-stage builds, production-ready |
| **Orchestration** | Kubernetes (future) or Docker Swarm | Scale from single server to enterprise deployment |

---

## 7. Key Architectural Decisions Ahead

### Decision 1: Mobile Sync Library
- **WatermelonDB** (recommended): Battle-tested, scales, has sync adapters
- **Custom SQLite**: Lighter weight, but requires building sync from scratch
- **Replicache**: Modern alternative if you want cutting-edge sync

### Decision 2: Tenant Isolation Strategy
- **Schema-based** (recommended for <100 tenants): Simpler data isolation
- **RLS-based**: Better if you plan 1000s of tenants later

### Decision 3: Sync Conflict Resolution
- **Last-Write-Wins** (recommended): Simple, fits time-tracking domain
- **CRDTs**: If you need collaborative features later

### Decision 4: Deployment Target
- **Docker Swarm** (easier): Good for <10 servers
- **Kubernetes** (recommended): Standard for SaaS, easier scaling

---

## Conclusion & Next Steps

Your technology choices are **solid and production-validated**. The stack is:
- ✅ Modern and maintained
- ✅ Proven in production SaaS apps
- ✅ Scalable from MVP to enterprise
- ✅ Cost-effective (open-source core)

**Immediate Next Steps:**
1. Create architectural decision records (ADRs) for the three decisions above
2. Prototype offline sync with WatermelonDB + mock NestJS endpoint
3. Build schema-based multi-tenancy proof-of-concept
4. Design database schema with tenant_id for RLS migration path

---

## Sources

### React Native Best Practices
- [Best Frameworks for Mobile App Development in 2026 | Refine](https://refine.dev/blog/mobile-app-development-frameworks/)
- [React Native App Development in 2026: Complete Guide | RapidNative](https://www.rapidnative.com/blogs/react-native-app-development)
- [React Native 2026: 0.84 New Architecture + Expo Stack Guide](https://adevs.com/blog/why-react-native-still-leads-cross-platform-development-in-2026/)
- [Top 10 React Native Best Practices for High-Performance Apps in 2026](https://reactnativecoders.com/latest-article/react-native-best-practices/)

### Offline-First Architecture
- [How to Implement Offline-First Architecture in React Native](https://oneuptime.com/blog/post/2026-01-15-react-native-offline-architecture/view)
- [Implementing Offline-First Architecture with Local Databases in React Native - InnovationM](https://www.innovationm.com/blog/react-native-offline-first-architecture-sqlite-local-database-guide/)
- [Best SQLite Solutions for React Native App Development in 2026 - Vibe Coding](https://vibe.forem.com/eira-wexford/best-sqlite-solutions-for-react-native-app-development-in-2026-3b5l)
- [TinyBase vs WatermelonDB vs RxDB 2026 — PkgPulse Blog](https://www.pkgpulse.com/blog/tinybase-vs-watermelondb-vs-rxdb-offline-first-2026)
- [React Native Advanced Pattern — Offline-First Sync with CRDTs & Local Storage | Medium](https://medium.com/@theHackHabitual/react-native-advanced-pattern-offline-first-sync-with-crdts-local-storage-7fe6699f1871)

### NestJS Multi-Tenant Architecture
- [Building Scalable SaaS: Multi-Tenant Architecture with PostgreSQL & TypeORM](https://blogs.pranitpatil.com/building-scalable-saas-multi-tenant-architecture-with-postgresql-and-typeorm-design-and-implementation)
- [NestJS and TypeORM — Efficient Schema-Level Multi-Tenancy with Auto Generated Migrations](https://dev.to/logeek/nestjs-and-typeorm-efficient-schema-level-multi-tenancy-with-auto-generated-migrations-a-dx-approach-jla)
- [Schema-based multitenancy with NestJS, TypeORM and PostgresSQL](https://thomasvds.com/schema-based-multitenancy-with-nest-js-type-orm-and-postgres-sql/)
- [Build Multi-Tenant SaaS with NestJS, Prisma, PostgreSQL: Complete RLS Implementation Guide](https://js.elitedev.in/js/build-multi-tenant-saas-with-nestjs-prisma-postgresql-complete-rls-implementation-guide-c377189c/)

### Real-Time Synchronization
- [How to Implement Background Sync in React Native](https://oneuptime.com/blog/post/2026-01-15-react-native-background-sync/view)
- [Building Real-Time Features in React Native: A Step-by-Step Guide | Codez Up](https://codezup.com/building-real-time-features-in-react-native-step-by-step-guide/)

### Docker & NestJS Containerization
- [How to Containerize a NestJS Application with Docker](https://oneuptime.com/blog/post/2026-02-08-how-to-containerize-a-nestjs-application-with-docker/view)
- [🐳 Dockerizing a Nest.js App: My Best Practices and Common Pitfalls | Medium](https://medium.com/@adnan172203/dockerizing-a-nest-js-app-my-best-practices-and-common-pitfalls-171a6112b8e2)
- [From Local to Production: Dockerizing a NestJS API | Medium](https://medium.com/@silverskytechnology/from-local-to-production-dockerizing-a-nestjs-api-e7d35ea2542d)
- [Using Docker with NestJS: A Complete 2026 Guide](https://copyprogramming.com/howto/how-to-use-docker-with-nestjs-apps)

### PostgreSQL Multi-Tenant Strategies
- [Managed database backup and recovery in a multi-tenant SaaS application | AWS](https://aws.amazon.com/blogs/database/managed-database-backup-and-recovery-in-a-multi-tenant-saas-application/)
- [Multi-tenant SaaS partitioning models for PostgreSQL - AWS Prescriptive Guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/saas-multitenant-managed-postgresql/partitioning-models.html)
- [PostgreSQL Docker backup strategies — How to backup PostgreSQL running in Docker containers](https://dev.to/piteradyson/postgresql-docker-backup-strategies-how-to-backup-postgresql-running-in-docker-containers-1bla)
- [Docker Postgres Backup/Restore Guide (with examples)](https://simplebackups.com/blog/docker-postgres-backup-restore-guide-with-examples)
