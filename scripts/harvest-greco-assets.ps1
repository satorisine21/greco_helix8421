param(
  [string[]]$Roots = @(
    "C:\Users\Sator\OneDrive",
    "C:\Users\Sator\CrossDevice",
    "C:\Users\Sator\Documents",
    "C:\Users\Sator\Downloads",
    "D:\",
    "E:\"
  ),
  [string]$OutDir = "C:\Users\Sator\macro-maestro\greco_helix8421\archive_roundups\knowledge",
  [switch]$Hash
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

function Get-DocxText {
  param([string]$Path)
  try {
    Add-Type -AssemblyName System.IO.Compression.FileSystem | Out-Null
    $zip = [IO.Compression.ZipFile]::OpenRead($Path)
    try {
      $entry = $zip.Entries | Where-Object { $_.FullName -eq "word/document.xml" } | Select-Object -First 1
      if (-not $entry) { return "" }
      $sr = New-Object IO.StreamReader($entry.Open())
      try {
        $xml = $sr.ReadToEnd()
      } finally {
        $sr.Close()
      }
    } finally {
      $zip.Dispose()
    }
    $text = $xml -replace "</w:p>", "`n"
    $text = $text -replace "<[^>]+>", " "
    $text = [Net.WebUtility]::HtmlDecode($text)
    $text = [regex]::Replace($text, "\s+", " ").Trim()
    return $text
  } catch {
    return ""
  }
}

function Get-TextLikeContent {
  param([string]$Path, [string]$Ext)
  if ($Ext -eq ".docx") { return Get-DocxText -Path $Path }
  if ($Ext -in @(".txt", ".md")) {
    try {
      return (Get-Content -Raw -Path $Path -ErrorAction Stop)
    } catch {
      return ""
    }
  }
  return ""
}

function Classify-Topic {
  param([string]$Name, [string]$Path)
  $n = ($Name + " " + $Path).ToLowerInvariant()
  if ($n -match "equation|latex|formula") { return "equations" }
  if ($n -match "uspto|patent|invention|summary") { return "patent" }
  if ($n -match "whitepaper|framework|manual|spec|integration") { return "spec" }
  if ($n -match "office lens|scan|scanner|hpscans") { return "scans" }
  if ($n -match "chatgpt|gpt") { return "gpt_assets" }
  if ($n -match "satori|ibmarchive|archive") { return "archive" }
  return "general"
}

function Classify-Type {
  param([string]$Ext)
  switch ($Ext) {
    ".docx" { "word_docx"; break }
    ".doc"  { "word_doc"; break }
    ".pdf"  { "pdf"; break }
    ".txt"  { "text"; break }
    ".md"   { "markdown"; break }
    ".rtf"  { "rtf"; break }
    ".jpg"  { "image"; break }
    ".jpeg" { "image"; break }
    ".png"  { "image"; break }
    ".heic" { "image"; break }
    default { "other" }
  }
}

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$stamp = Get-Date -Format "yyyy-MM-ddTHH-mm-ss"
$manifestPath = Join-Path $OutDir "greco_satori_manifest_$stamp.csv"
$snippetsPath = Join-Path $OutDir "greco_satori_snippets_$stamp.md"
$dupesPath = Join-Path $OutDir "greco_satori_duplicates_$stamp.csv"
$reportPath = Join-Path $OutDir "greco_satori_repo_candidates_$stamp.md"

$namePattern = "(?i)greco|satori|gpt|chatgpt|ibm|helix|chalex"
$extAllowed = @(".doc", ".docx", ".pdf", ".txt", ".md", ".rtf", ".jpg", ".jpeg", ".png", ".heic")

$rows = New-Object System.Collections.Generic.List[Object]

foreach ($root in $Roots) {
  if (-not (Test-Path $root)) { continue }
  Get-ChildItem -Path $root -Recurse -File -ErrorAction SilentlyContinue | ForEach-Object {
    $ext = $_.Extension.ToLowerInvariant()
    if ($extAllowed -notcontains $ext) { return }
    if ($_.Name -notmatch $namePattern -and $_.FullName -notmatch $namePattern) { return }

    $hashValue = ""
    if ($Hash) {
      try { $hashValue = (Get-FileHash -Algorithm SHA256 -Path $_.FullName -ErrorAction Stop).Hash.ToLowerInvariant() } catch { $hashValue = "" }
    }

    $topic = Classify-Topic -Name $_.Name -Path $_.FullName
    $type = Classify-Type -Ext $ext
    $rows.Add([pscustomobject]@{
      root_path = $root
      full_path = $_.FullName
      directory_path = $_.DirectoryName
      file_name = $_.Name
      extension = $ext
      file_type = $type
      topic = $topic
      bytes = $_.Length
      modified_at = $_.LastWriteTime.ToString("s")
      sha256 = $hashValue
    }) | Out-Null
  }
}

$rows | Sort-Object full_path | Export-Csv -NoTypeInformation -Encoding UTF8 -Path $manifestPath

$snippets = New-Object System.Collections.Generic.List[string]
$snippets.Add("# Greco/Satori Text Snippets") | Out-Null
$snippets.Add("") | Out-Null

$snippetTargets = $rows | Where-Object { $_.extension -in @(".docx", ".txt", ".md") } | Select-Object -First 120
foreach ($row in $snippetTargets) {
  $text = Get-TextLikeContent -Path $row.full_path -Ext $row.extension
  if ([string]::IsNullOrWhiteSpace($text)) { continue }
  $snippet = $text
  if ($snippet.Length -gt 1200) { $snippet = $snippet.Substring(0, 1200) + "..." }
  $snippets.Add("## $($row.file_name)") | Out-Null
  $snippets.Add("Path: " + $row.full_path) | Out-Null
  $snippets.Add("") | Out-Null
  $snippets.Add('```text') | Out-Null
  $snippets.Add($snippet) | Out-Null
  $snippets.Add('```') | Out-Null
  $snippets.Add("") | Out-Null
}
$snippets -join "`n" | Set-Content -Encoding UTF8 -Path $snippetsPath

if ($Hash) {
  $rows |
    Where-Object { -not [string]::IsNullOrWhiteSpace($_.sha256) } |
    Group-Object sha256 |
    Where-Object { $_.Count -gt 1 } |
    ForEach-Object {
      foreach ($item in $_.Group) {
        [pscustomobject]@{
          sha256 = $_.Name
          duplicate_count = $_.Count
          full_path = $item.full_path
          topic = $item.topic
          file_type = $item.file_type
        }
      }
    } |
    Export-Csv -NoTypeInformation -Encoding UTF8 -Path $dupesPath
}

$topicCounts = $rows | Group-Object topic | Sort-Object Count -Descending
$typeCounts = $rows | Group-Object file_type | Sort-Object Count -Descending
$topDirs = $rows | Group-Object directory_path | Sort-Object Count -Descending | Select-Object -First 20

$report = New-Object System.Collections.Generic.List[string]
$report.Add("# Greco/Satori Repository Candidates") | Out-Null
$report.Add("") | Out-Null
$report.Add("Generated: $(Get-Date -Format s)") | Out-Null
$report.Add("Manifest: " + $manifestPath) | Out-Null
$report.Add("Snippets: " + $snippetsPath) | Out-Null
if ($Hash) { $report.Add("Duplicates: " + $dupesPath) | Out-Null }
$report.Add("") | Out-Null
$report.Add("## Totals") | Out-Null
$report.Add("- Files matched: $($rows.Count)") | Out-Null
$report.Add("") | Out-Null
$report.Add("## Topic Distribution") | Out-Null
foreach ($g in $topicCounts) { $report.Add("- $($g.Name): $($g.Count)") | Out-Null }
$report.Add("") | Out-Null
$report.Add("## File Type Distribution") | Out-Null
foreach ($g in $typeCounts) { $report.Add("- $($g.Name): $($g.Count)") | Out-Null }
$report.Add("") | Out-Null
$report.Add("## Top Source Directories") | Out-Null
foreach ($g in $topDirs) { $report.Add("- $($g.Count) :: " + $g.Name) | Out-Null }
$report.Add("") | Out-Null
$report.Add("## Suggested Repo Additions") | Out-Null
$report.Add("- Canonical specs/manuals set: merge files tagged spec into a versioned docs/specs/ tree.") | Out-Null
$report.Add("- Equation corpus: normalize equations files into docs/equations/ with one source-of-truth index.") | Out-Null
$report.Add("- Patent packet: stage patent files into docs/uspto/ with dated revisions.") | Out-Null
$report.Add("- Scanner evidence set: map scans + duplicate hashes for cleanup and provenance in data/scans/manifest.csv.") | Out-Null
$report.Add("- GPT image history set: move gpt_assets images to data/gpt_images/ with EXIF/date metadata.") | Out-Null

$report -join "`n" | Set-Content -Encoding UTF8 -Path $reportPath

Write-Output "MANIFEST=$manifestPath"
Write-Output "SNIPPETS=$snippetsPath"
if ($Hash) { Write-Output "DUPLICATES=$dupesPath" }
Write-Output "REPORT=$reportPath"
Write-Output "TOTAL_FILES=$($rows.Count)"
