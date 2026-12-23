---
name: winmerge
description: Use WinMerge CLI to compare files and folders (two-way and three-way), generate diff reports (CSV/TSV/HTML/XML), resolve merge conflicts, launch visual comparisons, and compare binary/image/table files. Use when user asks to compare directories, diff files, merge changes, resolve conflicts with WinMerge, generate comparison reports, or filter by extension/folder.
---

# WinMerge

WinMerge is an open-source differencing and merging tool for Windows. CLI executable: `WinMergeU.exe` (user-scope install: `C:\Users\<YOUR_USERNAME>\AppData\Local\Programs\WinMerge\WinMergeU.exe`).

## Interactive workflow (ALWAYS follow before comparing)

Before running any comparison, use the `question` tool to ask the user:

1. **Compare type**: folder vs file? two-way vs three-way?
2. **Paths**: left (and middle/right if 3-way) paths
3. **Filters**: ask which file extensions to include/exclude, which folders to skip (e.g. `.git`, `node_modules`, `bin`, `obj`), and any size/date filters
4. **Report format**: CSV / TSV / HTML / XML / none (visual only)
5. **Comparison mode**: text (default) / binary / image / table

Only after collecting answers, build the filter and run WinMerge. See [REFERENCE.md](REFERENCE.md) for filter syntax and `/f` mask rules.

## Quick start

```powershell
$wm = "C:\Users\<YOUR_USERNAME>\AppData\Local\Programs\WinMerge\WinMergeU.exe"
. "$env:USERPROFILE\.agents\skills\winmerge\scripts\winmerge-helpers.ps1"

# Folder diff with CSV report, non-interactive, filtered
$res = Compare-WMFolders -Left "D:\a" -Right "D:\b" -Report "C:\tmp\diff.csv" `
    -IncludeExt "*.cs;*.xaml" -ExcludeDirs ".git;node_modules;bin;obj"
```

## Workflows

### 1. Compare two folders (with filters)

```powershell
Compare-WMFolders -Left "D:\a" -Right "D:\b" -Report "C:\tmp\diff.csv" `
    -IncludeExt "*.cs;*.xaml" -ExcludeDirs ".git;node_modules;bin;obj"
```

### 2. Compare two files

```powershell
Compare-WMFiles -Left "a.txt" -Right "b.txt" -Report "C:\tmp\diff.html"
```

### 3. Binary comparison

```powershell
Compare-WMFiles -Left "a.bin" -Right "b.bin" -Mode Binary
```

### 4. Image comparison

```powershell
Compare-WMFiles -Left "a.png" -Right "b.png" -Mode Image
```

### 5. Table (CSV) comparison

```powershell
Compare-WMFiles -Left "a.csv" -Right "b.csv" -Mode Table -TableDelimiter ","
```

### 6. Three-way merge (conflict resolution)

```powershell
Merge-WMFiles -Base "base.txt" -Mine "mine.txt" -Theirs "theirs.txt" -Output "merged.txt"
```

### 7. Visual comparison (open GUI for human)

```powershell
Start-WMVisual -Left "D:\a" -Right "D:\b" -Recursive
```

## PowerShell helpers

See [scripts/winmerge-helpers.ps1](scripts/winmerge-helpers.ps1) for `Compare-WMFolders`, `Compare-WMFiles`, `Merge-WMFiles`, `Start-WMVisual`, `New-WMFilterFile`.

## Reference

See [REFERENCE.md](REFERENCE.md) for full CLI parameter list, filter syntax (/f masks, .flt files), report formats, exit codes, and advanced options.
