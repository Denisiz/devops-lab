# Architecture

The lab is built around a small containerized application and the services that
usually appear around it in real infrastructure.

```text
User
  |
  v
Nginx reverse proxy
  |
  v
Python demo app
  |
  +-- /health
  +-- /metrics

Prometheus
  |
  +-- scrapes app metrics

Grafana
  |
  +-- uses Prometheus datasource
  +-- loads dashboard from provisioning files
```

## Components

- `app` - demo Python service with health and metrics endpoints
- `nginx` - reverse proxy for the application
- `prometheus` - metrics collection
- `grafana` - dashboards and visualization
- `node-exporter` - optional Linux host metrics with
  `docker-compose.linux.yml`

## Why This Project Exists

The goal is to show practical DevOps skills in a small, reproducible lab:

- containerization
- service composition
- reverse proxy configuration
- health checks
- monitoring
- documentation
- operational scripts
