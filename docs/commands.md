# Useful Commands

Start services:

```bash
docker compose up -d --build
```

Show service status:

```bash
docker compose ps
```

Show logs:

```bash
docker compose logs -f
```

Show app logs:

```bash
docker compose logs -f app
```

Check app:

```bash
curl http://localhost/health
curl http://localhost:8080/metrics
```

Check Prometheus targets:

```bash
curl http://localhost:9090/api/v1/targets
```

Restart one service:

```bash
docker compose restart nginx
```

Rebuild app:

```bash
docker compose up -d --build app
```

Stop everything:

```bash
docker compose down
```
