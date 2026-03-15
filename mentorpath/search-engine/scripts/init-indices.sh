#!/bin/bash

# Initialize OpenSearch indices

# Index for general search
curl -X PUT "localhost:9200/mentorpath" -H 'Content-Type: application/json' -d @config/index-settings.json

# Index for domains
curl -X PUT "localhost:9200/domains_index" -H 'Content-Type: application/json' -d @mappings/domains-mapping.json

# Index for courses
curl -X PUT "localhost:9200/courses_index" -H 'Content-Type: application/json' -d @mappings/courses-mapping.json

echo "Indices initialized successfully"
