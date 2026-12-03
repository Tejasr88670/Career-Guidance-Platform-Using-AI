param([string]$src, [string]$dst)
$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {
    $doc = $word.Documents.Open($src)
    $doc.SaveAs([ref]$dst, [ref]17)
    $doc.Close()
    Write-Host "SUCCESS: PDF created at $dst"
} finally {
    $word.Quit()
}
