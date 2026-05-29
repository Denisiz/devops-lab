#!/usr/bin/env sh
set -eu

APP_URL="${APP_URL:-http://localhost}"
PROMETHEUS_URL="${PROMETHEUS_URL:-http://localhost:9090/-/healthy}"
GRAFANA_URL="${GRAFANA_URL:-http://localhost:3000/api/health}"

check() {
  name="$1"
  url="$2"

  printf "Checking %s: %s\n" "$name" "$url"
  curl -fsS "$url" >/dev/null
}

check "app" "$APP_URL/health"
check "prometheus" "$PROMETHEUS_URL"
check "grafana" "$GRAFANA_URL"

echo "All checks passed."
