# Corredor - executa uma task da fila com o primeiro agente disponivel.
# Uso: powershell -NoProfile -ExecutionPolicy Bypass -File run-task.ps1 -TaskFile "J:\TacticsPVP_Art\tasks\task-26-....md"
param([string]$TaskFile)

$Base = "J:\TacticsPVP_Art"
$Corredor = Join-Path $Base "corredor"
$LogFile = Join-Path $Corredor "log.txt"
$AgentsFile = Join-Path $Corredor "agents.json"
$AttemptsFile = Join-Path $Corredor "attempts.txt"

function Write-Log([string]$Message) {
    $ts = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    "$ts $Message" | Out-File -FilePath $LogFile -Append -Encoding utf8
    Write-Host "$ts $Message"
}

function Test-QuotaError([string]$Text) {
    return ($Text -match "429" -or $Text -match "quota" -or $Text -match "rate limit" -or $Text -match "RESOURCE_EXHAUSTED")
}

$now = Get-Date

if (-not (Test-Path $TaskFile)) {
    Write-Log "ABORTADO: arquivo nao existe: $TaskFile"
    exit 1
}
$TaskName = Split-Path $TaskFile -Leaf
if ($TaskName -eq "README.md") {
    Write-Log "IGNORADO: README.md nao e task"
    exit 0
}

# Guarda 1: no maximo 3 tentativas por task; depois espera acao manual.
# Guarda 2: nao tenta de novo se a ultima tentativa foi ha menos de 10 min.
$attempts = @()
if (Test-Path $AttemptsFile) {
    $attempts = @(Get-Content $AttemptsFile | Where-Object { $_ -like "$TaskName|*" })
}
if ($attempts.Count -ge 3) {
    Write-Log "[$TaskName] tentativas esgotadas (3), aguardando acao manual"
    exit 0
}
if ($attempts.Count -gt 0) {
    $lastTime = [datetime](($attempts | Select-Object -Last 1).Split("|")[1])
    if (($now - $lastTime).TotalMinutes -lt 10) {
        Write-Log "[$TaskName] ignorado, tentativa recente ($lastTime)"
        exit 0
    }
}

$config = Get-Content $AgentsFile -Raw | ConvertFrom-Json
$tried = @()
$invoked = $false
$done = $false

foreach ($agent in $config.priority) {
    $paused = $config.paused_until.$agent
    if ($paused) {
        $until = [datetime]$paused
        if ($now -lt $until) {
            Write-Log "[$TaskName] $agent em pausa ate $until, pulando"
            continue
        }
    }
    $prompt = "Execute the task in this file exactly as written: $TaskFile. Follow it exactly. Work in $Base."
    Write-Log "[$TaskName] tentando $agent ..."
    $outFile = Join-Path $Corredor ("last-" + $agent + ".txt")
    $errFile = "$outFile.err"
    $invoked = $true
    try {
        if ($agent -eq "gemini") {
            $proc = Start-Process -FilePath "gemini" -ArgumentList @("-p", $prompt, "--approval-mode", "yolo") -WorkingDirectory $Base -NoNewWindow -Wait -PassThru -RedirectStandardOutput $outFile -RedirectStandardError $errFile
        } elseif ($agent -eq "copilot") {
            $proc = Start-Process -FilePath "copilot" -ArgumentList @("-p", $prompt, "--allow-all") -WorkingDirectory $Base -NoNewWindow -Wait -PassThru -RedirectStandardOutput $outFile -RedirectStandardError $errFile
        } else {
            Write-Log "[$TaskName] agente desconhecido: $agent"
            continue
        }
    } catch {
        Write-Log "[$TaskName] $agent nao iniciou: $($_.Exception.Message)"
        continue
    }
    $outText = ""
    if (Test-Path $outFile) { $outText += Get-Content $outFile -Raw -ErrorAction SilentlyContinue }
    if (Test-Path $errFile) { $outText += Get-Content $errFile -Raw -ErrorAction SilentlyContinue }
    $tried += $agent
    if (Test-QuotaError $outText) {
        $until = $now.AddMinutes([int]$config.cooldown_minutes)
        $config.paused_until.$agent = $until.ToString("o")
        $config | ConvertTo-Json -Depth 5 | Set-Content $AgentsFile -Encoding utf8
        Write-Log "[$TaskName] $agent sem cota (429), pausa ate $until"
        continue
    }
    if ($proc.ExitCode -eq 0) {
        Write-Log "[$TaskName] $agent terminou (exit 0)"
        $done = $true
        break
    } else {
        Write-Log "[$TaskName] $agent falhou (exit $($proc.ExitCode)), tentando proximo"
    }
}

if ($invoked) {
    "$TaskName|$($now.ToString('o'))" | Out-File -FilePath $AttemptsFile -Append -Encoding utf8
}
if (-not $done) {
    Write-Log "[$TaskName] nenhum agente conseguiu (tentados: $($tried -join ', ')). Task fica na fila para nova tentativa."
}
