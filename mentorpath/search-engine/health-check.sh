#!/bin/bash
# health-check.sh
# Checks if OpenSearch cluster is green or yellow

OPENSEARCH_URL="http://localhost:9200"

echo "Checking OpenSearch health..."
curl -s "$OPENSEARCH_URL/_cluster/health" | grep -E '"status":"(green|yellow)"' > /dev/null

if [ $? -eq 0 ]; then
    echo "OpenSearch is HEALTHY"
    exit 0
else
    echo "OpenSearch is UNHEALTHY or not reachable"
    exit 1
fi
