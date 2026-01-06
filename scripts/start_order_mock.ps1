# Start Order mock (PowerShell)
$module = "ecommerce_agent_project.mocks.order_mock:app"
$port = 8001
Write-Output "Starting Order mock on port $port"
Start-Process -NoNewWindow -FilePath uvicorn -ArgumentList "$module --host 0.0.0.0 --port $port --reload" -PassThru
