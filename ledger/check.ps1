$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$ledgerDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$repoRoot = Split-Path -Parent $ledgerDir
$worksPath = Join-Path $ledgerDir "works.csv"
$articlesPath = Join-Path $ledgerDir "articles.csv"

$errors = New-Object System.Collections.Generic.List[string]
$warnings = New-Object System.Collections.Generic.List[string]

# 1. Check UTF-8 no BOM and LF line endings
foreach ($p in @($worksPath, $articlesPath)) {
    $bytes = [System.IO.File]::ReadAllBytes($p)
    if ($bytes.Length -ge 3 -and $bytes[0] -eq 0xEF -and $bytes[1] -eq 0xBB -and $bytes[2] -eq 0xBF) {
        $errors.Add("BOM detected in $(Split-Path -Leaf $p)")
    }
    if ($bytes -contains 0x0D) {
        $errors.Add("CRLF detected in $(Split-Path -Leaf $p)")
    }
}

# 2. Validate works.csv
$validStatuses = @("candidate", "reserved", "in_progress", "drafted", "published", "skipped")
$works = Import-Csv -Path $worksPath -Encoding UTF8
$expectedWorkCols = @("work_id","status","owner","locked_at","title_ja","title_orig","aliases","author","aliases_author","parent_id","contains","volumes","existing_ja","source","license","folder","note")
$actualWorkCols = $works[0].PSObject.Properties.Name
if (($actualWorkCols -join ",") -ne ($expectedWorkCols -join ",")) {
    $errors.Add("works.csv header mismatch: $($actualWorkCols -join ',')")
}

$workIds = New-Object System.Collections.Generic.HashSet[string]
$now = Get-Date
foreach ($w in $works) {
    if ([string]::IsNullOrWhiteSpace($w.work_id)) {
        $errors.Add("Empty work_id found")
        continue
    }
    if (-not $workIds.Add($w.work_id)) {
        $errors.Add("Duplicate work_id: $($w.work_id)")
    }
    if ($w.status -notin $validStatuses) {
        $errors.Add("Invalid status '$($w.status)' for $($w.work_id)")
    }
    if ($w.status -in @("reserved", "in_progress") -and [string]::IsNullOrWhiteSpace($w.owner)) {
        $errors.Add("Missing owner for $($w.status) work: $($w.work_id)")
    }
    if ($w.status -eq "reserved" -and -not [string]::IsNullOrWhiteSpace($w.locked_at)) {
        try {
            $dt = [datetimeoffset]::Parse($w.locked_at)
            if (($now - $dt.LocalDateTime).TotalDays -gt 7) {
                $warnings.Add("Expired reservation (>7 days): $($w.work_id) (locked_at=$($w.locked_at))")
            }
        } catch {
            $warnings.Add("Unparseable locked_at for $($w.work_id): $($w.locked_at)")
        }
    }
    if (-not [string]::IsNullOrWhiteSpace($w.folder)) {
        $fp = Join-Path $repoRoot $w.folder
        if (-not (Test-Path $fp -PathType Container)) {
            $errors.Add("Folder not found for $($w.work_id): $($w.folder)")
        }
    }
}

# 3. Validate articles.csv
$articles = Import-Csv -Path $articlesPath -Encoding UTF8
$expectedArtCols = @("note_key","url","work_id","part","title","published_at","model","role")
$actualArtCols = $articles[0].PSObject.Properties.Name
if (($actualArtCols -join ",") -ne ($expectedArtCols -join ",")) {
    $errors.Add("articles.csv header mismatch: $($actualArtCols -join ',')")
}

$noteKeys = New-Object System.Collections.Generic.HashSet[string]
foreach ($a in $articles) {
    if ([string]::IsNullOrWhiteSpace($a.note_key)) {
        $errors.Add("Empty note_key in articles.csv")
        continue
    }
    if (-not $noteKeys.Add($a.note_key)) {
        $errors.Add("Duplicate note_key: $($a.note_key)")
    }
    if ($a.work_id -ne "non-translation" -and -not $workIds.Contains($a.work_id)) {
        $errors.Add("Unknown work_id '$($a.work_id)' in articles.csv for $($a.note_key)")
    }
}

Write-Host "Checked works.csv ($($works.Count) rows) and articles.csv ($($articles.Count) rows)."
foreach ($warn in $warnings) { Write-Host "[WARN] $warn" -ForegroundColor Yellow }
foreach ($err in $errors) { Write-Host "[ERROR] $err" -ForegroundColor Red }

if ($errors.Count -gt 0) {
    exit 1
}
Write-Host "OK: All ledger checks passed." -ForegroundColor Green
exit 0
