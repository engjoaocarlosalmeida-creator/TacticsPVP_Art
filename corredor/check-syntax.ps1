# Checa a sintaxe dos scripts do corredor e o JSON de agentes. So leitura, nao executa nada.
$files = @("J:\TacticsPVP_Art\corredor\run-task.ps1", "J:\TacticsPVP_Art\corredor\watcher.ps1")
foreach ($f in $files) {
    $tokens = $null
    $errors = $null
    [System.Management.Automation.Language.Parser]::ParseFile($f, [ref]$tokens, [ref]$errors) | Out-Null
    if ($errors -and $errors.Count -gt 0) {
        Write-Output "$f : ERRO"
        $errors | ForEach-Object { Write-Output ("  " + $_.Message) }
    } else {
        Write-Output "$f : sintaxe OK"
    }
}
try {
    Get-Content "J:\TacticsPVP_Art\corredor\agents.json" -Raw | ConvertFrom-Json | Out-Null
    Write-Output "agents.json : JSON OK"
} catch {
    Write-Output "agents.json : ERRO"
    Write-Output ("  " + $_.Exception.Message)
}
