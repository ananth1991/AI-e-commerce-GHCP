# Start Pricing mock (PowerShell)
$module = "ecommerce_agent_project.mocks.pricing_mock:app"
$port = 8003
Write-Output "Starting Pricing mock on port $port"
Start-Process -NoNewWindow -FilePath uvicorn -ArgumentList "$module --host 0.0.0.0 --port $port --reload" -PassThru
