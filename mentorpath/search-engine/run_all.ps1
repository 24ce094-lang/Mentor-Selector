Set-Location -Path $PSScriptRoot
Write-Host "Starting OpenSearch via docker-compose"
docker-compose up -d
Write-Host "OpenSearch started. Checking health..."
curl http://localhost:9200/_cat/health?v
