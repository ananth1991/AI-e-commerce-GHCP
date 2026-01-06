# Start Product mock (PowerShell)
$module = "ecommerce_agent_project.mocks.product_mock:app"
$port = 8002
Write-Output "Starting Product mock on port $port"
Start-Process -NoNewWindow -FilePath uvicorn -ArgumentList "$module --host 0.0.0.0 --port $port --reload" -PassThru
