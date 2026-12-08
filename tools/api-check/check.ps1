param(
  [Parameter(Mandatory=$true)][string]$BaseUrl,
  [Parameter(Mandatory=$true)][string]$ApiKey,
  [string]$Model
)
$BaseUrl = $BaseUrl.TrimEnd("/")
$h = @{ Authorization = "Bearer $ApiKey" }

Write-Host "== 1/3 list models ==" -ForegroundColor Cyan
try {
  $r = Invoke-WebRequest "$BaseUrl/models" -Headers $h -TimeoutSec 30
  Write-Host ("HTTP " + $r.StatusCode)
  $r.Content.Substring(0, [Math]::Min(300, $r.Content.Length))
} catch {
  Write-Host ("failed: " + $_.Exception.Message) -ForegroundColor Red
  exit 1
}

if (-not $Model) { Write-Host "(no model given, skip chat tests)"; exit 0 }

$body = @{ model = $Model; max_tokens = 16
           messages = @(@{ role = "user"; content = "ping" }) } | ConvertTo-Json -Depth 5

Write-Host "`n== 2/3 chat completion ==" -ForegroundColor Cyan
try {
  $r = Invoke-WebRequest "$BaseUrl/chat/completions" -Method Post -Headers $h `
        -ContentType "application/json" -Body ([Text.Encoding]::UTF8.GetBytes($body)) -TimeoutSec 60
  Write-Host ("HTTP " + $r.StatusCode)
  $r.Content.Substring(0, [Math]::Min(400, $r.Content.Length))
} catch { Write-Host ("failed: " + $_.Exception.Message) -ForegroundColor Red }
