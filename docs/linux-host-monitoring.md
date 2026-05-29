# Linux Host Monitoring

The default compose file is cross-platform and works on Windows with Docker
Desktop. Linux host metrics are kept in a separate override file because
`node-exporter` needs Linux-specific mount propagation:

```text
/:/host:ro,rslave
```

On Windows Docker Desktop this can fail with:

```text
path / is mounted on / but it is not a shared or slave mount
```

## Start With Linux Host Metrics

Use this only on a Linux Docker host:

```bash
docker compose -f docker-compose.yml -f docker-compose.linux.yml up -d --build
```

## Default Cross-Platform Start

Use this on Windows, macOS, or Linux when host metrics are not required:

```bash
docker compose up -d --build
```
