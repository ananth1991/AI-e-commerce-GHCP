# Start Memory mock (PowerShell)
$module = "ecommerce_agent_project.mocks.memory_mock:app"
$port = 8009
Write-Output "Starting Memory mock on port $port"
Start-Process -NoNewWindow -FilePath uvicorn -ArgumentList "$module --host 0.0.0.0 --port $port --reload" -PassThru
