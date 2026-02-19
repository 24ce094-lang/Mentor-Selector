#!/bin/bash

# Health check for OpenSearch
health_status=$(curl -s -X GET "localhost:9200/_cluster/health" | grep -o '"status":"[^"]*"')

if [[ $health_status == *"green"* ]] || [[ $health_status == *"yellow"* ]]; then
    echo "✓ OpenSearch is healthy"
    exit 0
else
    echo "✗ OpenSearch is not healthy"
    exit 1
fi
