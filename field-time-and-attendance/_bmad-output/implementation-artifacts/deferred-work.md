# Deferred Work

## Deferred from: code review of 0-1-initialize-react-native-mobile-project-with-obytes-starter (2026-05-18)

- Android build profiles present in `eas.json` despite iOS-only MVP spec — kept as template scaffold; decision to retain for post-MVP Android; known deviation
- Template env vars `EXPO_PUBLIC_VAR_NUMBER` / `EXPO_PUBLIC_VAR_BOOL` in `.env.example` — kept pending env.ts schema audit; must replace with real project vars before first production env setup
- Auth tokens stored in unencrypted MMKV (`src/lib/auth/utils.tsx`) — react-native-keychain is installed and designated for secure JWT token storage in Story 1.6; current scaffold is a placeholder
- React Query cache persisted to unencrypted MMKV (`src/lib/query-client.ts`) — broader architecture concern affecting all stories; encryption strategy should be decided at the architecture level before Sprint 1
- `isOnline` Zustand store never updated (`src/store/index.ts`) — stub by design per Story 0-1 spec; NetInfo subscription and offline-first wiring is deferred to Sprint 5 (Story 5.x offline stories)
- `feed/api.ts` usePosts and usePost share queryKey `['posts']` (`src/features/feed/api.ts`) — Obytes template code outside Story 0-1 reviewed scope; will be replaced when feed feature is implemented in Sprint 4

## Deferred from: code review of 0-1-initialize-react-native-mobile-project-with-obytes-starter re-review (2026-05-18, Group A)

- Template console.log in `login-screen.tsx` and `add-post-screen.tsx` — Obytes placeholder screens replaced entirely in Sprint 1 auth story
- Hardcoded fake auth tokens in login handler (`signIn({ access: 'access-token', refresh: 'refresh-token' })`) — template placeholder; Sprint 1 auth implementation replaces this screen
- `Math.random()` inside render in `post-card.tsx` causes image flicker on parent re-renders — Obytes template feed code, Sprint 4 replacement
- `Options` snap-point height calculation unbounded for large lists (`select.tsx`) — Obytes template UI component, not in MVP feature scope
- `FeedScreen` FlashList missing `estimatedItemSize` — Obytes template feed code, Sprint 4 replacement
- False async contract in `storage.ts` `setItem`/`removeItem` — synchronous MMKV wrapped as async to match persister interface shape; not causing bugs
- `[...messing].tsx` catch-all route name is original Obytes template filename — works correctly as catch-all; cosmetic only
- Switch thumb RTL animation direction inverted (`checkbox.tsx`) — Obytes template UI; RTL not in MVP scope
- `modal.tsx` useImperativeHandle returns null before mount — standard React ref pattern; callers use refs lazily post-mount
