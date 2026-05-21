import { Injectable, Logger } from '@nestjs/common';

@Injectable()
export class TenantService {
  private readonly logger = new Logger(TenantService.name);

  /**
   * Stub: set the active schema for the current request.
   * Full wiring to TypeORM DataSource.setSchema() is deferred to Story 2.2.
   */
  setSchema(tenantId: string): Promise<void> {
    this.logger.log(`[stub] Would switch to schema tenant_${tenantId}`);
    return Promise.resolve();
  }
}
