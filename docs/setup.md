# Setup

## Requirements

- Docker
- Docker Compose plugin
- curl

Check versions:

```bash
docker --version
docker compose version
curl --version
```

## Start

Create local environment file:

```bash
cp .env.example .env
```

Start the lab:

```bash
docker compose up -d --build
```

This is the default cross-platform mode. It works on Windows with Docker
Desktop.

Open services:

- App: <http://localhost>
- App health: <http://localhost/health>
- App metrics: <http://localhost:8080/metrics>
- Prometheus: <http://localhost:9090>
- Grafana: <http://localhost:3000>

Default Grafana credentials:

```text
admin / admin
```

## Stop

```bash
docker compose down
```

Remove volumes:

```bash
docker compose down -v
```

## Optional Linux Host Metrics

On a Linux Docker host you can also start `node-exporter`:

```bash
docker compose -f docker-compose.yml -f docker-compose.linux.yml up -d --build
```

Do not use this override on Windows Docker Desktop.
