# Start all mock MCP servers in background
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
Push-Location $scriptDir\..

$services = @(
    @{module='ecommerce_agent_project.mocks.order_mock:app'; port=8001},
    @{module='ecommerce_agent_project.mocks.product_mock:app'; port=8002},
    @{module='ecommerce_agent_project.mocks.pricing_mock:app'; port=8003},
    @{module='ecommerce_agent_project.mocks.identity_mock:app'; port=8004},
    @{module='ecommerce_agent_project.mocks.payments_mock:app'; port=8005},
    @{module='ecommerce_agent_project.mocks.faq_mock:app'; port=8006},
    @{module='ecommerce_agent_project.mocks.validator_mock:app'; port=8007},
    @{module='ecommerce_agent_project.mocks.escalation_mock:app'; port=8008},
    @{module='ecommerce_agent_project.mocks.memory_mock:app'; port=8009},
    @{module='ecommerce_agent_project.mocks.logging_mock:app'; port=8010}
)

foreach ($s in $services) {
    Write-Output "Starting $($s.module) on port $($s.port)"
    Start-Process -NoNewWindow -FilePath uvicorn -ArgumentList "$($s.module) --host 0.0.0.0 --port $($s.port) --reload" -PassThru
}

Pop-Location
Write-Output "All mocks started (background processes)."
