# Start Streamlit UI (PowerShell) - improved: pick free port or kill existing process
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
Push-Location $scriptDir\..

# Determine default port reliably
if ($env:STREAMLIT_PORT -and ($env:STREAMLIT_PORT -match '^[0-9]+$')) {
    $defaultPort = [int]$env:STREAMLIT_PORT
} else {
    $defaultPort = 8501
}
$maxPortAttempts = 10
$chosenPort = $null
Write-Output "Default port: $defaultPort"
Write-Output "Checking ports $defaultPort..($defaultPort + $maxPortAttempts - 1)"

function Test-Port($p) {
    try {
        $c = Get-NetTCPConnection -LocalPort $p -ErrorAction SilentlyContinue
        return $c -ne $null
    } catch {
        return $false
    }
}

for ($i = 0; $i -lt $maxPortAttempts; $i++) {
    $p = $defaultPort + $i
    Write-Output ("Testing port {0}" -f $p)
    if (-not (Test-Port $p)) {
        Write-Output ("Port {0} is free" -f $p)
        $chosenPort = $p
        break
    }

    # try to find and stop the owning process if possible
    $conns = Get-NetTCPConnection -LocalPort $p -ErrorAction SilentlyContinue
    if ($conns) {
        foreach ($conn in $conns) {
            $pid = $conn.OwningProcess
            Write-Output "Port $p is in use by PID $pid. Attempting to stop..."
            try {
                Stop-Process -Id $pid -Force -ErrorAction Stop
                Start-Sleep -Seconds 1
                if (-not (Test-Port $p)) {
                    $chosenPort = $p
                    break
                }
            } catch {
                Write-Warning ("Could not stop process {0} on port {1}: {2}" -f $pid, $p, $($_))
                # continue to next possible owning process
            }
        }
        if ($chosenPort) { break }
    }
}

if (-not $chosenPort) {
    Write-Error "No free port found in range $defaultPort..($defaultPort + $maxPortAttempts -1)"
    Pop-Location
    exit 1
}

Write-Output "Starting Streamlit on port $chosenPort"

# Prefer the venv-provided streamlit executable if present
$repoRoot = Resolve-Path "$scriptDir\.."
$venvStreamlit = Join-Path $repoRoot "venv\Scripts\streamlit.exe"
if (Test-Path $venvStreamlit) {
    $exe = $venvStreamlit
} else {
    $exe = "streamlit"
}

# Start Streamlit detached
$proc = Start-Process -FilePath $exe -ArgumentList "run ecommerce_agent_project/app.py --server.port $chosenPort --server.runOnSave true" -PassThru
Start-Sleep -Milliseconds 500
if ($proc -and $proc.Id) {
    Write-Output ("Started Streamlit (PID {0}) on port {1}" -f $proc.Id, $chosenPort)
} else {
    Write-Output "Started Streamlit (process handle not available) on port $chosenPort"
}

Pop-Location
