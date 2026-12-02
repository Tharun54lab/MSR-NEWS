#!/bin/bash
set -e

for i in {1..15}; do
    if curl -fsS http://localhost:8000/health; then
        echo "News application is healthy"
        exit 0
    fi
    sleep 4
done

echo "News application health check failed"
exit 1