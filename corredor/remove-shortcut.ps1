$p = "C:\Users\joaoc\Desktop\Iniciar Corredor.lnk"
if (Test-Path $p) { Remove-Item $p -Force; Write-Output "Removido: $p" } else { Write-Output "Ja nao existe: $p" }
