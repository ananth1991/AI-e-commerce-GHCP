# Start FAQ mock (PowerShell)
$module = "ecommerce_agent_project.mocks.faq_mock:app"
$port = 8006
Write-Output "Starting FAQ mock on port $port"
Start-Process -NoNewWindow -FilePath uvicorn -ArgumentList "$module --host 0.0.0.0 --port $port --reload" -PassThru
