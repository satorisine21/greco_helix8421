param(
  [string]$ReleaseRoot = ".\release",
  [string[]]$AssurRoots = @("C:\Users\ASSUR\OneDrive\Documents"),
  [switch]$SkipHarvest,
  [switch]$SkipTests,
  [int]$RetainCount = 5,
  [switch]$NoLatest,
  [switch]$NoChecksums
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

function Run-Step {
  param([string]$Name, [scriptblock]$Action)
  Write-Host "==> $Name"
  & $Action
}

function Copy-IfExists {
  param(
    [string]$Source,
    [string]$DestinationDir
  )
  if (Test-Path $Source) {
    Copy-Item -Path $Source -Destination $DestinationDir -Force
  } else {
    Write-Host "WARN missing: $Source"
  }
}

function Write-Sha256File {
  param([string]$BaseDir, [string]$OutPath)
  $lines = @()
  Get-ChildItem -Path $BaseDir -Recurse -File |
    Sort-Object FullName |
    ForEach-Object {
      $hash = (Get-FileHash -Algorithm SHA256 -Path $_.FullName).Hash.ToLowerInvariant()
      $rel = Resolve-Path -Path $_.FullName -Relative
      if ($rel.StartsWith(".\")) { $rel = $rel.Substring(2) }
      $lines += "$hash  $rel"
    }
  $lines | Set-Content -Path $OutPath -Encoding utf8
}

Run-Step "Run full consolidation pipeline" {
  $cmd = @(
    "-ExecutionPolicy", "Bypass",
    "-File", ".\scripts\run-full-consolidation.ps1",
    "-AssurRoots"
  ) + $AssurRoots
  if ($SkipHarvest) { $cmd += "-SkipHarvest" }
  if ($SkipTests) { $cmd += "-SkipTests" }
  powershell @cmd
}

$releaseRootAbs = [System.IO.Path]::GetFullPath((Join-Path (Get-Location) $ReleaseRoot))
$stamp = Get-Date -Format "yyyyMMdd_HHmmss"
$packetDir = Join-Path $releaseRootAbs ("greco_packet_" + $stamp)
$docsDir = Join-Path $packetDir "docs"
$dataDir = Join-Path $packetDir "data"

Run-Step "Create release directories" {
  New-Item -ItemType Directory -Path $docsDir -Force | Out-Null
  New-Item -ItemType Directory -Path $dataDir -Force | Out-Null
}

Run-Step "Copy presentation docs" {
  $docFiles = @(
    ".\docs\greco-master-brief.md",
    ".\docs\greco-release-checklist-v1.md",
    ".\docs\greco-presentation-outline-v1.md",
    ".\docs\ibm-archive-consolidation-brief.md",
    ".\docs\greco-finalization-brief.md",
    ".\docs\greco-next-step-loop.md",
    ".\docs\greco-command-center.md",
    ".\docs\greco-design-reference.md",
    ".\docs\greco-verify.md",
    ".\docs\google-drive-link-intake.md",
    ".\reports\recent_repo_summary.md",
    ".\app\docs\recent_repo_summary.md",
    ".\grecoarmour21\public\briefs\recent_repo_summary.md"
  )
  foreach ($f in $docFiles) {
    Copy-IfExists -Source $f -DestinationDir $docsDir
  }
}

Run-Step "Copy key CSV data" {
  $csvFiles = @(
    ".\archive_roundups\consolidated\ibm_archive_master.csv",
    ".\archive_roundups\consolidated\assur_ibm_inventory.csv",
    ".\archive_roundups\consolidated\canonical_reference_map.csv",
    ".\archive_roundups\consolidated\greco_finishup_intake.csv",
    ".\archive_roundups\consolidated\google_drive_link_intake.csv",
    ".\reports\recent_repo_summary.json",
    ".\grecoarmour21\public\briefs\recent_repo_summary.json"
  )
  foreach ($f in $csvFiles) {
    Copy-IfExists -Source $f -DestinationDir $dataDir
  }
}

Run-Step "Write packet manifest" {
  $manifestPath = Join-Path $packetDir "PACKET_MANIFEST.txt"
  $lines = @()
  $lines += "GRECO Release Packet"
  $lines += "Generated: " + (Get-Date -Format s)
  $lines += "Packet directory: " + (Resolve-Path $packetDir)
  $lines += ""
  $lines += "Docs:"
  Get-ChildItem -Path $docsDir -File | Sort-Object Name | ForEach-Object { $lines += " - docs/" + $_.Name }
  $lines += ""
  $lines += "Data:"
  Get-ChildItem -Path $dataDir -File | Sort-Object Name | ForEach-Object { $lines += " - data/" + $_.Name }
  $lines += ""
  $lines += "Run command:"
  $lines += "powershell -ExecutionPolicy Bypass -File .\scripts\export-release-packet.ps1"
  $lines | Set-Content -Path $manifestPath -Encoding utf8
}

Run-Step "Zip packet" {
  $zipPath = $packetDir + ".zip"
  if (Test-Path $zipPath) { Remove-Item -Path $zipPath -Force }
  Compress-Archive -Path (Join-Path $packetDir "*") -DestinationPath $zipPath -CompressionLevel Optimal
}

if (-not $NoChecksums) {
  Run-Step "Write checksums" {
    $sumPath = Join-Path $packetDir "SHA256SUMS.txt"
    Push-Location $packetDir
    try {
      Write-Sha256File -BaseDir "." -OutPath $sumPath
    } finally {
      Pop-Location
    }
    $zipPath = $packetDir + ".zip"
    $zipHash = (Get-FileHash -Algorithm SHA256 -Path $zipPath).Hash.ToLowerInvariant()
    $zipHash | Set-Content -Path ($zipPath + ".sha256.txt") -Encoding utf8
  }
}

if (-not $NoLatest) {
  Run-Step "Update latest packet mirror" {
    $latestDir = Join-Path $releaseRootAbs "latest"
    if (Test-Path $latestDir) {
      Remove-Item -Path $latestDir -Recurse -Force
    }
    Copy-Item -Path $packetDir -Destination $latestDir -Recurse
  }
}

if ($RetainCount -gt 0) {
  Run-Step "Prune old packets (retain $RetainCount)" {
    $packets = Get-ChildItem -Path $releaseRootAbs -Directory -Filter "greco_packet_*" |
      Sort-Object Name -Descending
    if ($packets.Count -gt $RetainCount) {
      $toDelete = $packets[$RetainCount..($packets.Count - 1)]
      foreach ($d in $toDelete) {
        Remove-Item -Path $d.FullName -Recurse -Force
        $z = $d.FullName + ".zip"
        if (Test-Path $z) { Remove-Item -Path $z -Force }
        $zh = $z + ".sha256.txt"
        if (Test-Path $zh) { Remove-Item -Path $zh -Force }
      }
    }
  }
}

Run-Step "Update release index" {
  $indexPath = Join-Path $releaseRootAbs "RELEASE_INDEX.txt"
  $lines = @()
  $lines += "GRECO Release Index"
  $lines += "Updated: " + (Get-Date -Format s)
  $lines += ""
  Get-ChildItem -Path $releaseRootAbs -Directory -Filter "greco_packet_*" |
    Sort-Object Name -Descending |
    ForEach-Object {
      $zip = $_.FullName + ".zip"
      $size = if (Test-Path $zip) { (Get-Item $zip).Length } else { 0 }
      $lines += "$($_.Name)  zip_bytes=$size"
    }
  $lines | Set-Content -Path $indexPath -Encoding utf8
}

Write-Host "==> Complete"
Write-Host "Packet: $packetDir"
Write-Host "Zip: $($packetDir + '.zip')"
