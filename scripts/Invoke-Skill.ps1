<#
.SYNOPSIS
PowerShell runner for standalone skill repository prj-offsite-quarterly-planning.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/prj-offsite-quarterly-planning'
)

$ErrorActionPreference = 'Stop'
$SkillId = '443'
$SkillSlug = 'prj-offsite-quarterly-planning'
$RepoUrl = 'https://github.com/vbc-official/prj-offsite-quarterly-planning.git'

$RequiredInputs = @(
    @{ Field = 'Offsite Goals & Decisions'; Detail = 'Top 3-5 concrete decisions or artifacts the team must leave with.' },
    @{ Field = 'Participant List & Logistics'; Detail = 'Headcount, roles, duration (e.g., 1.5 days), and in-person/hybrid format.' },
    @{ Field = 'Pre-Work Inputs'; Detail = 'Prior-quarter metrics, customer insights, and proposed roadmap candidates.' },
    @{ Field = 'Budget & Energy Constraints'; Detail = 'Venue, meals, travel fatigue, and accessibility needs.' }
)
$Checklist = @(
    'Offsite Charter with 3-5 explicit decision/output goals.',
    'Pre-Read Packet & Pre-Work Survey (sent >= 72h ahead).',
    'Time-boxed Facilitated Agenda with session methods, breaks, and social blocks.',
    'Post-Offsite Decision & Action Log published within 48 hours.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Designing Productive Team Offsites and Quarterly Planning Workshops'
            Category = 'Operations, Projects & Leadership'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
