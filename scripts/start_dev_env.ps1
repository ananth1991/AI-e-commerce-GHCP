# Start dev environment: all mocks + streamlit
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
Push-Location $scriptDir\..
Write-Output "Starting all mocks..."
& .\scripts\start_all_mocks.ps1
Start-Sleep -Seconds 2
Write-Output "Starting Streamlit UI..."
& .\scripts\start_streamlit.ps1
Pop-Location
Write-Output "Dev environment started."