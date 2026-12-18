<#
.SYNOPSIS
PowerShell runner for standalone skill repository tax-vat-rate-8pct-classifier.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/tax-vat-rate-8pct-classifier'
)

$ErrorActionPreference = 'Stop'
$SkillId = '028'
$SkillSlug = 'tax-vat-rate-8pct-classifier'
$RepoUrl = 'https://github.com/vbc-official/tax-vat-rate-8pct-classifier.git'

$RequiredInputs = @(
    @{ Field = 'Danh mục hàng hóa, dịch vụ'; Detail = 'Tên hàng hóa dịch vụ, mô tả chi tiết, bản chất giao dịch và mã HS (nếu nhập khẩu).' },
    @{ Field = 'Mã ngành sản phẩm theo QĐ 43'; Detail = 'Mã ngành sản phẩm cấp 7 hoặc mô tả nhóm ngành kinh doanh của doanh nghiệp.' },
    @{ Field = 'Loại khách hàng & nơi tiêu dùng'; Detail = 'Bán nội địa, bán cho doanh nghiệp chế xuất (DNCX) hay xuất khẩu ra nước ngoài.' },
    @{ Field = 'Phương pháp tính thuế'; Detail = 'Doanh nghiệp nộp thuế theo phương pháp khấu trừ (giảm xuống 8%) hay trực tiếp trên doanh thu (giảm 20% mức tỷ lệ %).' }
)
$Checklist = @(
    'Bảng mapping mã hàng hóa dịch vụ với thuế suất GTGT (KCT, 0%, 5%, 8%, 10%) và mã ngành QĐ 43.',
    'Phụ lục giảm thuế GTGT theo NĐ 174/2025/NĐ-CP đính kèm tờ khai 01/GTGT.',
    'Checklist kiểm tra 4 điều kiện áp dụng thuế suất 0% cho hàng xuất khẩu.',
    'Thông báo cập nhật danh mục thuế suất trên phần mềm bán hàng và HĐĐT.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Phân loại thuế suất GTGT 0/5/8/10/KCT và Phụ lục giảm thuế NĐ 174/2025'
            Category = 'Thuế & Kế toán Doanh nghiệp 2026'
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
