# Start Identity mock (PowerShell)
$module = "ecommerce_agent_project.mocks.identity_mock:app"
$port = 8004
Write-Output "Starting Identity mock on port $port"
Start-Process -NoNewWindow -FilePath uvicorn -ArgumentList "$module --host 0.0.0.0 --port $port --reload" -PassThru
