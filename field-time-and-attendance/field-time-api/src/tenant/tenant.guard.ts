import { CanActivate, ExecutionContext, Injectable } from '@nestjs/common';

/**
 * Multi-tenancy schema-switching flow (full wiring in Story 2.2):
 *
 * 1. Request arrives with JWT containing tenant_id claim.
 * 2. TenantGuard validates the authenticated user belongs to that tenant_id.
 * 3. TenantService.setSchema(tenant_id) calls TypeORM DataSource.setSchema("tenant_<uuid>").
 * 4. All subsequent queries in this request execute against the tenant-isolated schema.
 * 5. After the request completes, the schema is reset (request-scoped, never global).
 * 6. No cross-tenant query leakage is possible at the SQL level.
 *
 * This guard is registered in TenantModule but NOT applied globally yet — Story 2.2 activates it.
 */
@Injectable()
export class TenantGuard implements CanActivate {
  // eslint-disable-next-line @typescript-eslint/no-unused-vars
  canActivate(_context: ExecutionContext): boolean {
    // Stub: always passes. Story 2.2 wires JWT extraction and TenantService.setSchema().
    return true;
  }
}
