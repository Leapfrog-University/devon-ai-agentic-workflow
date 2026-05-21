import 'reflect-metadata';
import { DataSource } from 'typeorm';
import * as dotenv from 'dotenv';

dotenv.config();

export const AppDataSource = new DataSource({
  type: 'postgres',
  host: process.env['DATABASE_HOST'] ?? 'localhost',
  port: parseInt(process.env['DATABASE_PORT'] ?? '5432', 10),
  username: process.env['DATABASE_USER'] ?? 'postgres',
  password: process.env['DATABASE_PASSWORD'] ?? '',
  database: process.env['DATABASE_NAME'] ?? 'field_time',
  schema: process.env['DATABASE_SCHEMA'] ?? 'public',
  synchronize: false,
  logging: ['error', 'warn'],
  entities: ['src/**/*.entity.ts'],
  migrations: ['src/database/migrations/*.ts'],
  migrationsTableName: 'typeorm_migrations',
  extra: {
    max: 10,
    idleTimeoutMillis: 30000,
  },
});
