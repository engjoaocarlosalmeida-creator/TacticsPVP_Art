# Vigia - olha a pasta tasks e dispara o corredor quando chega uma task nova.
# Tambem re-tenta a cada 5 min as tasks que ficaram esperando (ex.: sem cota).
# Para parar: fecha a janela do PowerShell (ou Ctrl+C).
$Base = "J:\TacticsPVP_Art"
$TasksDir = Join-Path $Base "tasks"
$Corredor = Join-Path $Base "corredor"
$LogFile = Join-Path $Corredor "log.txt"
$Runner = Join-Path $Corredor "run-task.ps1"

function Write-Log([string]$Message) {
    $ts = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    "$ts $Message" | Out-File -FilePath $LogFile -Append -Encoding utf8
    Write-Host "$ts $Message"
}

Write-Log "Vigia ligado, olhando $TasksDir"
Write-Host "Deixe esta janela aberta. Para parar o vigia, feche a janela."

$watcher = New-Object System.IO.FileSystemWatcher
$watcher.Path = $TasksDir
$watcher.Filter = "*.md"
$watcher.IncludeSubdirectories = $false
$watcher.EnableRaisingEvents = $false

function Invoke-Task([string]$path, [string]$name) {
    if ($name -eq "README.md") { return }
    # Espera o arquivo ficar estavel (a copia terminou).
    Start-Sleep -Seconds 3
    if (-not (Test-Path $path)) { return }
    $size1 = (Get-Item $path).Length
    Start-Sleep -Seconds 2
    if (-not (Test-Path $path)) { return }
    $size2 = (Get-Item $path).Length
    if ($size1 -ne $size2) { return }
    Write-Log "[Vigia] Nova task: $name"
    & powershell -NoProfile -ExecutionPolicy Bypass -File $Runner -TaskFile $path
}

$loops = 0
while ($true) {
    $change = $watcher.WaitForChanged("Created", 5000)
    if (-not $change.TimedOut) {
        Invoke-Task $change.FullPath $change.Name
    }
    $loops++
    if ($loops -ge 60) {
        $loops = 0
        Get-ChildItem $TasksDir -Filter "task-*.md" | ForEach-Object {
            Write-Log "[Vigia] Re-tentando: $($_.Name)"
            & powershell -NoProfile -ExecutionPolicy Bypass -File $Runner -TaskFile $_.FullName
        }
    }
}
