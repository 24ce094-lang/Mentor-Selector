#!/bin/bash
# init-indices.sh
# Creates the mentors index in OpenSearch if it doesn't exist

OPENSEARCH_URL="http://localhost:9200"
INDEX_NAME="mentors"

# Wait for OpenSearch to be available
echo "Waiting for OpenSearch to start on $OPENSEARCH_URL..."
until curl -s "$OPENSEARCH_URL" > /dev/null; do
    sleep 2
done

echo "OpenSearch is up. Checking if index '$INDEX_NAME' exists..."

HTTP_STATUS=$(curl -s -o /dev/null -w "%{http_code}" "$OPENSEARCH_URL/$INDEX_NAME")

if [ "$HTTP_STATUS" -eq 200 ]; then
    echo "Index '$INDEX_NAME' already exists."
else
    echo "Creating index '$INDEX_NAME'..."
    
    # Combine settings and mappings into one payload
    PAYLOAD=$(jq -n \
        --argjson settings "$(< index-settings.json)" \
        --argjson mappings "$(< mentors-mapping.json)" \
        '{settings: $settings, mappings: $mappings}')

    RESPONSE=$(curl -s -X PUT "$OPENSEARCH_URL/$INDEX_NAME" \
         -H "Content-Type: application/json" \
         -d "$PAYLOAD")
    
    echo "Creation response: $RESPONSE"
fi
