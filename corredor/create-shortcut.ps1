# Cria um atalho na Area de Trabalho para iniciar o vigia do corredor.
$desktop = [Environment]::GetFolderPath("Desktop")
$w = New-Object -ComObject WScript.Shell
$s = $w.CreateShortcut("$desktop\Iniciar Corredor.lnk")
$s.TargetPath = "J:\TacticsPVP_Art\corredor\start-watcher.bat"
$s.WorkingDirectory = "J:\TacticsPVP_Art\corredor"
$s.Description = "Inicia o vigia do corredor de tasks (TacticsPVP)"
$s.Save()
Write-Output "Atalho criado: $desktop\Iniciar Corredor.lnk"
