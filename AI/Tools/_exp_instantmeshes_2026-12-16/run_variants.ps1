$ErrorActionPreference = "Continue"
$exe = "J:\TacticsPVP_Art\AI\Tools\InstantMeshes.exe"
$dir = "J:\TacticsPVP_Art\AI\Tools\_exp_instantmeshes_2026-12-16"
$hair = "$dir\hair_highpoly.obj"
$whole = "J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_autofix\stage2_03_highpoly_segmented.obj"
# nome, entrada, args (sem -o)
$variants = @(
  @("L_whole_generico_atual", $whole, @("-f","9000","-c","20","-S","2")),
  @("A_hair_sem_b",           $hair,  @("-f","1328","-c","20","-S","2")),
  @("B_hair_b",               $hair,  @("-f","1328","-c","20","-S","2","-b")),
  @("B2_hair_b_repeat",       $hair,  @("-f","1328","-c","20","-S","2","-b")),
  @("C_hair_b_crease10",      $hair,  @("-f","1328","-c","10","-S","2","-b")),
  @("D_hair_b_crease40",      $hair,  @("-f","1328","-c","40","-S","2","-b")),
  @("E_hair_b_smooth0",       $hair,  @("-f","1328","-c","20","-S","0","-b")),
  @("F_hair_b_smooth5",       $hair,  @("-f","1328","-c","20","-S","5","-b")),
  @("G_hair_b_f650",          $hair,  @("-f","650","-c","20","-S","2","-b")),
  @("H_hair_b_f2656",         $hair,  @("-f","2656","-c","20","-S","2","-b")),
  @("I_hair_b_rosy2",         $hair,  @("-f","1328","-c","20","-S","2","-b","-r","2")),
  @("J_hair_b_intrinsic",     $hair,  @("-f","1328","-c","20","-S","2","-b","-i")),
  @("K_hair_b_posy6",         $hair,  @("-f","1328","-c","20","-S","2","-b","-p","6"))
)
foreach ($v in $variants) {
  $name = $v[0]; $input = $v[1]; $args = $v[2]
  $out = "$dir\$name.obj"
  $sw = [System.Diagnostics.Stopwatch]::StartNew()
  $log = & $exe @args -o $out $input 2>&1 | Out-String
  $sw.Stop()
  $secs = [math]::Round($sw.Elapsed.TotalSeconds, 2)
  $exists = Test-Path $out
  $size = if ($exists) { (Get-Item $out).Length } else { 0 }
  "=== $name | args: $($args -join ' ') | tempo_s=$secs | exit=$LASTEXITCODE | out_bytes=$size"
  $log.Trim()
}
"DONE"
