Set-Location -Path $PSScriptRoot
npm install
Write-Host "Starting main backend (server.js)"
Start-Process -FilePath node -ArgumentList "server.js"
Start-Process -FilePath node -ArgumentList "mentor_server.js"
Write-Host "Backend servers started (main + mentor_server)"
