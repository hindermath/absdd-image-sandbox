#Requires -Version 7
<#
.SYNOPSIS
Liest die PowerShell-Entscheidungen für T043.
Reads PowerShell decisions for T043.
.DESCRIPTION
Nur Parserzugriff. Kein Dot-Sourcing. Offsets zählen UTF-16-Codeeinheiten.
Parse only. Do not source scripts. Offsets count UTF-16 code units.
#>
[CmdletBinding()]
param([Parameter(Mandatory)][string]$InputList)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Add-Decision {
    param([string]$Kind, $Node, $Expression = $null, [object[]]$Arms = @(),
          [string[]]$Outcomes = @('taken','other-or-failure'))
    $item = [ordered]@{
        line = $Node.Extent.StartLineNumber
        column = $Node.Extent.StartColumnNumber
        construct = $Kind
        candidateOutcomes = $Outcomes
        markers = $Arms
    }
    if ($Expression) {
        $item.condition = @($Expression.Extent.StartOffset, $Expression.Extent.EndOffset)
    }
    $sites.Add($item)
}

function New-Arm {
    param([int]$Offset, [string]$Outcome)
    @{offset = $Offset; outcome = $Outcome}
}

foreach ($file in (Get-Content -Raw -LiteralPath $InputList | ConvertFrom-Json)) {
    $errorsFound = $null
    $tokens = $null
    $ast = [System.Management.Automation.Language.Parser]::ParseFile(
        $file, [ref]$tokens, [ref]$errorsFound)
    if ($errorsFound.Count) {throw "PowerShell parse error $file at $($errorsFound[0].Extent.StartLineNumber)"}
    $sites = [System.Collections.Generic.List[object]]::new()
    $nodes = $ast.FindAll({param($n)
        $n.GetType().Name -in @('IfStatementAst','WhileStatementAst','DoWhileStatementAst',
            'DoUntilStatementAst','ForStatementAst','ForEachStatementAst','SwitchStatementAst',
            'BinaryExpressionAst','TernaryExpressionAst','PipelineChainAst','CatchClauseAst',
            'TrapStatementAst','AssignmentStatementAst','CommandAst')
    }, $true)
    foreach ($n in $nodes) {
        switch ($n.GetType().Name) {
            'IfStatementAst' {
                $first = $true
                foreach ($c in $n.Clauses) {
                    if ($first) {Add-Decision 'if' $n $c.Item1}
                    else {Add-Decision 'elseif' $c.Item1 $c.Item1}
                    $first = $false
                }
            }
            'TernaryExpressionAst' {Add-Decision 'ternary' $n $n.Condition}
            'WhileStatementAst' {Add-Decision 'while' $n $n.Condition}
            'DoWhileStatementAst' {Add-Decision 'do-while' $n $n.Condition}
            'DoUntilStatementAst' {Add-Decision 'do-until' $n $n.Condition}
            'ForStatementAst' {Add-Decision 'for' $n $n.Condition}
            'ForEachStatementAst' {
                $arms = @(New-Arm ($n.Body.Extent.StartOffset + 1) 'taken')
                # Only a normal fallthrough with no early break proves loop exhaustion.
                if ($n.Parent -is [System.Management.Automation.Language.StatementBlockAst] -or
                    $n.Parent -is [System.Management.Automation.Language.NamedBlockAst]) {
                    if (-not $n.Body.Find({param($x)
                        $x -is [System.Management.Automation.Language.BreakStatementAst]}, $true)) {
                        $arms += New-Arm $n.Extent.EndOffset 'other-or-failure'
                    }
                }
                Add-Decision 'foreach' $n -Arms $arms
            }
            'SwitchStatementAst' {
                $outcomes = @()
                $arms = @()
                foreach ($c in $n.Clauses) {
                    $name = "arm:$($c.Item1.Extent.StartLineNumber)"
                    if ($name -in $outcomes) {$name += ":$($c.Item1.Extent.StartColumnNumber)"}
                    $outcomes += $name
                    $arms += New-Arm ($c.Item2.Extent.StartOffset + 1) $name
                }
                $outcomes += 'unmatched-or-default'
                if ($n.Default) {
                    $arms += New-Arm ($n.Default.Extent.StartOffset + 1) 'unmatched-or-default'
                }
                Add-Decision 'switch' $n -Arms $arms -Outcomes $outcomes
            }
            'BinaryExpressionAst' {
                # Log only the boolean LHS. The RHS retains its original lazy evaluation.
                if ($n.Operator -in 'And','Or') {
                    Add-Decision $n.Operator.ToString().ToLowerInvariant() $n $n.Left
                } elseif ($n.Operator -eq 'QuestionQuestion') {Add-Decision 'coalesce' $n $n.Left}
            }
            'AssignmentStatementAst' {
                if ($n.Operator -eq 'QuestionQuestionEquals') {Add-Decision 'coalesce-assign' $n}
            }
            'PipelineChainAst' {Add-Decision 'chain' $n}
            'CatchClauseAst' {
                $arms = @((New-Arm ($n.Body.Extent.StartOffset + 1) 'taken'),
                          (New-Arm ($n.Parent.Body.Extent.EndOffset - 1) 'other-or-failure'))
                Add-Decision 'catch' $n -Arms $arms
            }
            'TrapStatementAst' {Add-Decision 'trap' $n}
            'CommandAst' {
                if ($n.GetCommandName() -in 'ForEach-Object','%','Where-Object','?') {
                    Add-Decision 'pipeline-filter-or-loop' $n
                }
            }
        }
    }
    [pscustomobject]@{file=$file;sites=$sites} | ConvertTo-Json -Compress -Depth 8
}
