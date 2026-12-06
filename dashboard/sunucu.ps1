# Python yoksa: bu klasoru http://localhost:8787 adresinde sunar (sadece bu bilgisayar).
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$l = New-Object System.Net.HttpListener; $l.Prefixes.Add('http://localhost:8787/')
try { $l.Start() } catch { Write-Host "Sunucu acilamadi: $($_.Exception.Message)"; Write-Host 'Yedek: index.html dosyasina cift tikla.'; Start-Process (Join-Path $root 'index.html'); Read-Host 'Kapatmak icin Enter'; exit }
Write-Host "Panel: http://localhost:8787  (kapatmak icin pencereyi kapat)"
$types = @{'.html'='text/html; charset=utf-8';'.js'='application/javascript; charset=utf-8';'.json'='application/json'}
while ($l.IsListening) { $c = $l.GetContext(); $p = $c.Request.Url.LocalPath.TrimStart('/'); if ($p -eq '') { $p = 'index.html' }
  $f = Join-Path $root $p
  if ((Test-Path $f -PathType Leaf) -and ((Resolve-Path $f).Path.StartsWith($root))) { $b = [IO.File]::ReadAllBytes($f); $e = [IO.Path]::GetExtension($f)
    $c.Response.ContentType = $(if ($types[$e]) { $types[$e] } else { 'application/octet-stream' }); $c.Response.OutputStream.Write($b,0,$b.Length) }
  else { $c.Response.StatusCode = 404 }
  $c.Response.Close() }
