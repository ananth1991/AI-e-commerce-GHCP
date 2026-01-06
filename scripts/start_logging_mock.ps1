# Start Logging mock (PowerShell)
$module = "ecommerce_agent_project.mocks.logging_mock:app"
$port = 8010
Write-Output "Starting Logging mock on port $port"
Start-Process -NoNewWindow -FilePath uvicorn -ArgumentList "$module --host 0.0.0.0 --port $port --reload" -PassThru
