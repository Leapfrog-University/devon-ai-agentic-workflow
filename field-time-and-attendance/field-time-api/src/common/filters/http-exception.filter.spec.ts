import { HttpExceptionFilter } from './http-exception.filter';
import { BadRequestException, HttpStatus } from '@nestjs/common';
import { ArgumentsHost } from '@nestjs/common';

function buildMockHost(mockResponse: {
  status: (code: number) => { json: (body: unknown) => void };
  json: (body: unknown) => void;
}): ArgumentsHost {
  return {
    switchToHttp: () => ({
      getResponse: () => mockResponse,
      getRequest: () => ({ url: '/test', method: 'GET' }),
    }),
  } as unknown as ArgumentsHost;
}

describe('HttpExceptionFilter', () => {
  let filter: HttpExceptionFilter;
  let capturedStatus: number;
  let capturedBody: unknown;
  let mockResponse: ReturnType<typeof buildMockResponse>;

  function buildMockResponse() {
    return {
      status: (code: number) => {
        capturedStatus = code;
        return {
          json: (body: unknown) => {
            capturedBody = body;
          },
        };
      },
      json: (body: unknown) => {
        capturedBody = body;
      },
    };
  }

  beforeEach(() => {
    filter = new HttpExceptionFilter();
    capturedStatus = 0;
    capturedBody = undefined;
    mockResponse = buildMockResponse();
  });

  it('returns correct JSON shape for a 400 BadRequestException', () => {
    const exception = new BadRequestException('Validation failed');
    filter.catch(exception, buildMockHost(mockResponse));

    expect(capturedStatus).toBe(HttpStatus.BAD_REQUEST);
    const body = capturedBody as Record<string, unknown>;
    expect(body['statusCode']).toBe(HttpStatus.BAD_REQUEST);
    expect(typeof body['message']).toBe('string');
    expect(typeof body['error']).toBe('string');
  });

  it('returns 500 with generic message for unknown errors', () => {
    const exception = new Error('Something crashed');
    filter.catch(exception, buildMockHost(mockResponse));

    expect(capturedStatus).toBe(HttpStatus.INTERNAL_SERVER_ERROR);
    const body = capturedBody as Record<string, unknown>;
    expect(body['statusCode']).toBe(HttpStatus.INTERNAL_SERVER_ERROR);
    expect(body['message']).toBe('An unexpected error occurred');
    expect(body['error']).toBe('INTERNAL_SERVER_ERROR');
  });

  it('does not expose internal error details in 500 response', () => {
    const exception = new Error(
      'DB connection string: postgresql://user:secret@host/db',
    );
    filter.catch(exception, buildMockHost(mockResponse));

    expect(JSON.stringify(capturedBody)).not.toContain('secret');
    const body = capturedBody as Record<string, unknown>;
    expect(body['message']).toBe('An unexpected error occurred');
  });
});
