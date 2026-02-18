param(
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

if (-not $SkipHarvest) {
  Run-Step "Harvest GRECO assets" {
    powershell -ExecutionPolicy Bypass -File .\scripts\harvest-greco-assets.ps1 -Hash
  }
} else {
  Write-Host "==> Skip harvest"
}

Run-Step "Scan ASSUR archive roots" {
  powershell -ExecutionPolicy Bypass -File .\scripts\scan-assur-archive.ps1 -Roots $AssurRoots
}

Run-Step "Build IBM archive consolidation brief (with ASSUR include)" {
  python .\scripts\build-ibm-archive-brief.py --include-csv .\archive_roundups\consolidated\assur_ibm_inventory.csv
}

Run-Step "Build GRECO finalization brief" {
  python .\scripts\build-greco-finalization.py
}

Run-Step "Build Google Drive link intake (if input exists)" {
  $latestInput = Get-ChildItem -Path .\archive_roundups\intake -File -Filter "google_drive_links_*.txt" -ErrorAction SilentlyContinue |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 1
  if ($null -ne $latestInput) {
    python .\scripts\build-drive-link-intake.py --input $latestInput.FullName
  } else {
    Write-Host "No google_drive_links_*.txt found in archive_roundups/intake; skipping."
  }
}

Run-Step "Build canonical reference index" {
  python .\scripts\build-reference-index.py
}

Run-Step "Build finish-up intake" {
  python .\scripts\build-greco-finishup-intake.py
}

Run-Step "Build next-step loop brief" {
  python .\scripts\build-greco-loop-brief.py
}

Run-Step "Sync recent repo materials" {
  python .\scripts\sync-repo-materials.py
}

Run-Step "Build GRECO master brief" {
  python .\scripts\build-master-brief.py
}

if (-not $SkipTests) {
  Run-Step "Run GRECO verifier tests" {
    python -m unittest tests/test_greco_verify.py
  }
  if (Test-Path .\greco-failure-atlas\tests\test_atlas.py) {
    Run-Step "Run failure-atlas tests" {
      python -m unittest .\greco-failure-atlas\tests\test_atlas.py
    }
  }
} else {
  Write-Host "==> Skip tests"
}

Write-Host "==> Complete"
Write-Host "Master brief: docs/greco-master-brief.md"
