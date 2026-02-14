param(
  [string]$ReleaseRoot = ".\release",
  [string[]]$AssurRoots = @("C:\Users\ASSUR\OneDrive\Documents"),
  [switch]$SkipHarvest,
  [switch]$SkipTests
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

$stamp = Get-Date -Format "yyyyMMdd_HHmmss"
$packetDir = Join-Path $ReleaseRoot ("greco_packet_" + $stamp)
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
    ".\docs\greco-command-center.md",
    ".\docs\greco-design-reference.md",
    ".\docs\greco-verify.md"
  )
  foreach ($f in $docFiles) {
    Copy-IfExists -Source $f -DestinationDir $docsDir
  }
}

Run-Step "Copy key CSV data" {
  $csvFiles = @(
    ".\archive_roundups\consolidated\ibm_archive_master.csv",
    ".\archive_roundups\consolidated\assur_ibm_inventory.csv",
    ".\archive_roundups\consolidated\canonical_reference_map.csv"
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

Write-Host "==> Complete"
Write-Host "Packet: $packetDir"
Write-Host "Zip: $($packetDir + '.zip')"
