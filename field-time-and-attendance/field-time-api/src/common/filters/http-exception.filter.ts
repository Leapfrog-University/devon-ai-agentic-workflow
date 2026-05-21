import {
  ExceptionFilter,
  Catch,
  ArgumentsHost,
  HttpException,
  HttpStatus,
  Logger,
} from '@nestjs/common';
import { Request, Response } from 'express';

@Catch()
export class HttpExceptionFilter implements ExceptionFilter {
  private readonly logger = new Logger(HttpExceptionFilter.name);

  catch(exception: unknown, host: ArgumentsHost): void {
    const ctx = host.switchToHttp();
    const response = ctx.getResponse<Response>();
    const request = ctx.getRequest<Request>();

    let statusCode: number;
    let message: string;
    let error: string;
    let details: unknown;

    if (exception instanceof HttpException) {
      statusCode = exception.getStatus();
      const exceptionResponse = exception.getResponse();

      if (typeof exceptionResponse === 'string') {
        message = exceptionResponse;
        error = HttpStatus[statusCode] ?? 'HTTP_ERROR';
      } else if (
        typeof exceptionResponse === 'object' &&
        exceptionResponse !== null
      ) {
        const resp = exceptionResponse as Record<string, unknown>;
        message = (resp['message'] as string) ?? exception.message;
        error =
          (resp['error'] as string) ?? HttpStatus[statusCode] ?? 'HTTP_ERROR';
        details = resp['details'];
      } else {
        message = exception.message;
        error = HttpStatus[statusCode] ?? 'HTTP_ERROR';
      }
    } else {
      statusCode = HttpStatus.INTERNAL_SERVER_ERROR;
      message = 'An unexpected error occurred';
      error = 'INTERNAL_SERVER_ERROR';
      this.logger.error('Unhandled exception', {
        path: request.url,
        method: request.method,
        error: exception instanceof Error ? exception.stack : String(exception),
      });
    }

    const body: Record<string, unknown> = { statusCode, message, error };
    if (details !== undefined) {
      body['details'] = details;
    }

    response.status(statusCode).json(body);
  }
}
