param(
  [Parameter(Mandatory = $true)]
  [string]$ManifestCsv,
  [string]$OutCsv = "C:\Users\Sator\macro-maestro\greco_helix8421\archive_roundups\knowledge\manifest_doc_pdf_duplicates.csv"
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$rows = Import-Csv $ManifestCsv | Where-Object { $_.extension -in @(".pdf", ".docx") }
$hashed = New-Object System.Collections.Generic.List[Object]

foreach ($row in $rows) {
  if (-not (Test-Path $row.full_path)) { continue }
  try {
    $h = (Get-FileHash -Algorithm SHA256 -Path $row.full_path -ErrorAction Stop).Hash.ToLowerInvariant()
  } catch {
    continue
  }
  $hashed.Add([pscustomobject]@{
    sha256 = $h
    full_path = $row.full_path
    file_name = $row.file_name
    extension = $row.extension
    topic = $row.topic
    bytes = $row.bytes
  }) | Out-Null
}

$dupes = $hashed | Group-Object sha256 | Where-Object { $_.Count -gt 1 } | ForEach-Object {
  foreach ($item in $_.Group) {
    [pscustomobject]@{
      sha256 = $_.Name
      duplicate_count = $_.Count
      full_path = $item.full_path
      file_name = $item.file_name
      extension = $item.extension
      topic = $item.topic
      bytes = $item.bytes
    }
  }
}

$dupes | Export-Csv -NoTypeInformation -Encoding UTF8 -Path $OutCsv
Write-Output "DUPLICATES=$OutCsv"
Write-Output "HASHED_FILES=$($hashed.Count)"
Write-Output "DUPLICATE_ROWS=$($dupes.Count)"
