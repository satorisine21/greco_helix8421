param(
  [string[]]$Roots = @(
    "C:\Users\ASSUR\OneDrive",
    "C:\Users\ASSUR\Documents"
  ),
  [string]$OutCsv = "C:\Users\Sator\macro-maestro\greco_helix8421\archive_roundups\consolidated\assur_ibm_inventory.csv"
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$patterns = @(
  "ibm",
  "archive",
  "scan",
  "office lens",
  "library document station",
  "satori",
  "greco",
  "assur",
  "assurance"
)

$allowedExt = @(".pdf", ".jpg", ".jpeg", ".png", ".heic", ".docx", ".txt", ".md")

function Is-Relevant {
  param([string]$Path, [string]$Name)
  $blob = (($Path + " " + $Name).ToLowerInvariant())
  foreach ($p in $patterns) {
    if ($blob.Contains($p)) { return $true }
  }
  return $false
}

function Get-FileType {
  param([string]$Ext)
  switch ($Ext) {
    ".pdf" { "pdf"; break }
    ".jpg" { "image"; break }
    ".jpeg" { "image"; break }
    ".png" { "image"; break }
    ".heic" { "image"; break }
    ".docx" { "word_docx"; break }
    ".txt" { "text"; break }
    ".md" { "markdown"; break }
    default { "other" }
  }
}

$rows = New-Object System.Collections.Generic.List[Object]
foreach ($root in $Roots) {
  if (-not (Test-Path $root)) { continue }
  Get-ChildItem -Path $root -Recurse -File -ErrorAction SilentlyContinue | ForEach-Object {
    $ext = $_.Extension.ToLowerInvariant()
    if ($allowedExt -notcontains $ext) { return }
    if (-not (Is-Relevant -Path $_.FullName -Name $_.Name)) { return }
    $topic = "archive"
    if ($_.FullName.ToLowerInvariant().Contains("equation")) { $topic = "equations" }
    elseif ($_.FullName.ToLowerInvariant().Contains("spec")) { $topic = "spec" }
    elseif ($_.FullName.ToLowerInvariant().Contains("patent") -or $_.FullName.ToLowerInvariant().Contains("uspto")) { $topic = "patent" }
    elseif ($_.FullName.ToLowerInvariant().Contains("scan") -or $_.FullName.ToLowerInvariant().Contains("office lens")) { $topic = "scans" }

    $rows.Add([pscustomobject]@{
      source_manifest = "assur_scan"
      root_path = $root
      full_path = $_.FullName
      directory_path = $_.DirectoryName
      file_name = $_.Name
      extension = $ext
      file_type = Get-FileType -Ext $ext
      topic = $topic
      bytes = $_.Length
      modified_at = $_.LastWriteTime.ToString("s")
    }) | Out-Null
  }
}

$outDir = Split-Path -Parent $OutCsv
if ($outDir) { New-Item -ItemType Directory -Path $outDir -Force | Out-Null }
$rows | Sort-Object full_path | Export-Csv -NoTypeInformation -Encoding UTF8 -Path $OutCsv
Write-Output "ASSUR_ROWS=$($rows.Count)"
Write-Output "ASSUR_CSV=$OutCsv"
