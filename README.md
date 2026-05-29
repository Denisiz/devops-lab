# DevOps Lab

![Linux](https://img.shields.io/badge/Linux-333333?logo=linux&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Nginx](https://img.shields.io/badge/Nginx-009639?logo=nginx&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-F46800?logo=grafana&logoColor=white)

A compact DevOps practice lab with a containerized application, Nginx reverse
proxy, health checks, metrics, Prometheus, Grafana, and operational scripts.

The repository is designed as a portfolio project: it shows how a small service
can be packaged, started, monitored, checked, and documented.

## What This Project Demonstrates

- Docker and Docker Compose
- Nginx reverse proxy configuration
- Application health checks
- Prometheus metrics scraping
- Grafana datasource and dashboard provisioning
- Basic operational scripts
- Clear infrastructure documentation
- Optional Linux host monitoring with node-exporter

## Architecture

```text
User -> Nginx -> App
              -> /health
              -> /metrics

Prometheus -> App metrics
Grafana    -> Prometheus datasource
```

Linux host metrics are available through an optional compose override:
[docs/linux-host-monitoring.md](docs/linux-host-monitoring.md)

More details: [docs/architecture.md](docs/architecture.md)

## Services

| Service | URL | Purpose |
| --- | --- | --- |
| App | http://localhost | Demo application |
| App health | http://localhost/health | Health endpoint |
| App metrics | http://localhost:8080/metrics | Prometheus metrics |
| Prometheus | http://localhost:9090 | Metrics storage and queries |
| Grafana | http://localhost:3000 | Dashboards |

## Quick Start

```bash
cp .env.example .env
docker compose up -d --build
docker compose ps
```

Check the application:

```bash
curl http://localhost/health
```

Run basic checks:

```bash
sh scripts/healthcheck.sh
```

Grafana default credentials:

```text
admin / admin
```

## Project Structure

```text
devops-lab/
|-- app/
|   |-- Dockerfile
|   `-- server.py
|-- docs/
|   |-- architecture.md
|   |-- commands.md
|   |-- linux-host-monitoring.md
|   `-- setup.md
|-- monitoring/
|   |-- grafana/
|   `-- prometheus/
|-- nginx/
|   `-- default.conf
|-- scripts/
|   |-- deploy.sh
|   `-- healthcheck.sh
|-- .env.example
|-- docker-compose.linux.yml
`-- docker-compose.yml
```

## Documentation

- [Setup](docs/setup.md)
- [Architecture](docs/architecture.md)
- [Useful commands](docs/commands.md)
- [Linux host monitoring](docs/linux-host-monitoring.md)

## Roadmap

- [ ] Add GitHub Actions pipeline
- [ ] Add Ansible server bootstrap example
- [ ] Add alerting rules for Prometheus
- [ ] Add Loki for log aggregation
- [ ] Add Kubernetes manifests
- [ ] Add screenshots of Grafana dashboard

## License

MIT
