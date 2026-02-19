#!/bin/bash

# Initialize OpenSearch indices

# Index for general search
curl -X PUT "localhost:9200/mentorpath" -H 'Content-Type: application/json' -d @config/index-settings.json

# Index for careers
curl -X PUT "localhost:9200/careers" -H 'Content-Type: application/json' -d @mappings/careers-mapping.json

# Index for courses
curl -X PUT "localhost:9200/courses" -H 'Content-Type: application/json' -d @mappings/courses-mapping.json

echo "Indices initialized successfully"
