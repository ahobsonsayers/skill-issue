# Docker Compose files

Apply to all new and edited `compose.yaml` files; flag violations when reviewing. Also follow the final newline and comment rules in [SKILL.md](../SKILL.md).

Do not apply to other YAML files (workflows, Helm, etc.).

Contents: filename, service key order, common mistakes.

## Filename

Always `compose.yaml` (and `compose.override.yaml` where used) in the repo root — never `docker-compose.yaml` or `docker-compose.yml`.

## No Preamble

The file starts directly at `services:` — no explanatory preamble comments at the top. Keep a comment only for a non-obvious constraint (why a port is loopback-only, why a build arg exists), stated in one line where it applies.

```yaml
# good
services:
  jobs-worker:
    container_name: jobs-worker
```

## Service Key Order

Write service keys in this order, dropping the ones not used:

1. `container_name`
2. `image`
3. `build`
4. `restart`
5. `networks`
6. `ports`
7. `volumes`
8. `env_file`
9. `environment`
10. `labels`

Top level: `services` first, then top-level `volumes`/`networks` declarations.

```yaml
# good
services:
  jobs-worker:
    container_name: jobs-worker
    image: ghcr.io/example/jobs-worker:latest
    build: .
    restart: unless-stopped
    ports:
      - "127.0.0.1:8080:8080"
    volumes:
      - ./data:/var/lib/jobs
    env_file: .env

# bad: build before container_name, env_file before volumes
services:
  jobs-worker:
    build: .
    image: ghcr.io/example/jobs-worker:latest
    env_file: .env
    volumes:
      - ./data:/var/lib/jobs
    container_name: jobs-worker
```

## Loopback By Default

Publish ports to host loopback by default: `127.0.0.1:port:port`. Docker's `port:port` publishes on all interfaces; that is only for a service deliberately exposed (e.g. behind a trusted proxy that needs a wider bind) — when you do that, note why inline. The container may still listen on `0.0.0.0` inside; the host bind is the safety net. Always quote the mapping: YAML can read an unquoted `22:22` as a base-60 number.

```yaml
# good
ports:
  - "127.0.0.1:8080:8080"

# bad: publishes to every interface
ports:
  - "8080:8080"
```

## Common Mistakes

- `docker-compose.yaml`, `docker-compose.yml` — name it `compose.yaml`.
- Opening the file with a block comment explaining the file's purpose — start at `services:`.
- Bare `port:port` port publishes — publish `127.0.0.1:port:port` unless the service is deliberately exposed, with a one-line inline note saying why.
- Unquoted port mappings: always quote `"HOST:CONTAINER"`. YAML can read an unquoted `22:22` as a base-60 number.
