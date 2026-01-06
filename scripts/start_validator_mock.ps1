# Start Validator mock (PowerShell)
$module = "ecommerce_agent_project.mocks.validator_mock:app"
$port = 8007
Write-Output "Starting Validator mock on port $port"
Start-Process -NoNewWindow -FilePath uvicorn -ArgumentList "$module --host 0.0.0.0 --port $port --reload" -PassThru
