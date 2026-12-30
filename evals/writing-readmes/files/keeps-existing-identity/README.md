<p align="center">
  <h1 align="center">jobs-queue</h1>
  <p align="center">A self-hosted queue for background jobs.</p>
</p>

[Features](#features) · [Usage](#usage) · [Docs](docs/)

## Features

- Durable job queue backed by PostgreSQL
- Retries with configurable backoff

## Usage

```bash
docker compose up -d
```

## Development

Build and run from source with:

```bash
go run ./cmd/queue
```

Run tests before opening a pull request:

```bash
go test ./...
```

## Contributing

See CONTRIBUTING.md.
