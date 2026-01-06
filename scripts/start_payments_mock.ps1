# Start Payments mock (PowerShell)
$module = "ecommerce_agent_project.mocks.payments_mock:app"
$port = 8005
Write-Output "Starting Payments mock on port $port"
Start-Process -NoNewWindow -FilePath uvicorn -ArgumentList "$module --host 0.0.0.0 --port $port --reload" -PassThru
