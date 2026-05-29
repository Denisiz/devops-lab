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
