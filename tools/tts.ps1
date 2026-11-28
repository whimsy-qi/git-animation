param(
  [Parameter(Mandatory = $true)][string]$Json,
  [Parameter(Mandatory = $true)][string]$OutDir,
  [string]$Voice = "Microsoft Kangkang",
  [int]$Rate = 1,
  [string]$Ffmpeg = "D:\研究生相关\智能设计\.tools\ffmpeg-9.1-essentials_build\bin\ffmpeg.exe",
  [string]$Ffprobe = "D:\研究生相关\智能设计\.tools\ffmpeg-9.1-essentials_build\bin\ffprobe.exe"
)

Add-Type -AssemblyName System.Speech
New-Item -ItemType Directory -Force $OutDir | Out-Null
$items = Get-Content -Raw -Encoding UTF8 $Json | ConvertFrom-Json
$rows = @()
foreach ($it in $items) {
  $wav = Join-Path $OutDir ($it.id + ".wav")
  $mp3 = Join-Path $OutDir ($it.id + ".mp3")
  $s = New-Object System.Speech.Synthesis.SpeechSynthesizer
  try { $s.SelectVoice($Voice) } catch { Write-Host "MISSING VOICE $Voice"; exit 1 }
  $s.Rate = $Rate
  $s.SetOutputToWaveFile($wav)
  $s.Speak($it.text)
  $s.SetOutputToNull()
  $s.Dispose()
  & $Ffmpeg -y -loglevel error -i $wav -ac 1 -ar 24000 -b:a 64k $mp3
  Remove-Item $wav -Force
  $dur = [double](& $Ffprobe -v error -show_entries format=duration -of csv=p=0 $mp3)
  $rows += [pscustomobject]@{ id = $it.id; start = [double]$it.start; dur = [math]::Round($dur, 2); end = [math]::Round([double]$it.start + $dur, 2) }
}
$rows | Format-Table -AutoSize | Out-String | Write-Host
$rows | ConvertTo-Json -Depth 3 | Set-Content -Encoding UTF8 (Join-Path $OutDir "vo-index.json")
Write-Output "DONE $OutDir"
