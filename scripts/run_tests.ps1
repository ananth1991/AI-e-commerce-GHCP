# Run pytest with virtual environment activated
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
Push-Location $scriptDir\..
Write-Output "Running tests..."
pytest -q
Pop-Location
