$root = "d:\MagneticsWebsite\MagneticsWebsite\magnetics-pump\magnetics-pump"
Remove-Item (Join-Path $root "_cleanup.ps1") -Force
Get-ChildItem -Path $root -Filter "_*" -File | Select-Object -ExpandProperty Name
"--- done ---"
