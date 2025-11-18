#!/bin/bash

services=(
  "minio:9000"
  "rabbitmq:5672"
  "clickhouse:8123"
  "prefect:4200"
)

echo "Waiting for services to be ready..."

for s in "${services[@]}"; do
  host="${s%%:*}"
  port="${s##*:}"
  while ! nc -z $host $port; do
    echo "  - $s is not ready yet. Retrying in 1 second..."
    sleep 1
  done
  echo "$s is ready"
done

echo "All services are ready!"

exec "$@"
