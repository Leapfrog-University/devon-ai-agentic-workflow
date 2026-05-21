# ─── Stage 1: Build ───────────────────────────────────────────────────────────
FROM golang:1.25-alpine AS builder

WORKDIR /app
COPY go.mod go.sum ./
RUN go mod download

COPY . .
RUN CGO_ENABLED=0 GOOS=linux go build -o menu-service ./cmd/api

# ─── Stage 2: Minimal Runtime Image ───────────────────────────────────────────
FROM alpine:latest
RUN apk add --no-cache ca-certificates

WORKDIR /app
COPY --from=builder /app/menu-service .

EXPOSE 8081
CMD ["./menu-service"]
