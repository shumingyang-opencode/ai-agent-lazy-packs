# WinMerge CLI Reference

## Executable

`C:\Users\<YOUR_USERNAME>\AppData\Local\Programs\WinMerge\WinMergeU.exe`

## General syntax

```
WinMergeU [/?]
WinMergeU [/r] [/r-] [/e] [/f filter] [/m method] [/t window-type] ...
          [/x] [/xq] [/s] [/sw] [/s-] [/g group] [/ul] [/um] [/ur] [/u]
          [/wl] [/wm] [/wr] [/new] [/self-compare] [/clipboard-compare]
          [/minimize] [/maximize] [/fl] [/fm] [/fr] [/l linenumber] [/c charpos]
          [/table-delimiter delimiter] [/dl leftdesc] [/dm middledesc] [/dr rightdesc]
          [/al] [/am] [/ar] [/noninteractive] [/noprefs] [/enableexitcode]
          [/ignorews] [/ignoreblanklines] [/ignorecase] [/ignoreeol] [/ignorecodepage]
          [/ignorecomments] [/unpacker name] [/prediffer name] [/cp codepage]
          [/fileext ext] [/cfg name=value] [/inifile inifile]
          leftpath [middlepath] rightpath [/o outputpath] [/or reportpath]

WinMergeU conflictfile
```

## Exit codes (with /enableexitcode)

| Code | Meaning |
|------|---------|
| 0 | Identical (no differences) |
| 1 | Different |
| 2 | Error |

## Key parameters

| Param | Description |
|-------|-------------|
| `/r` | Recursive: compare all files in all subfolders |
| `/r-` | Compare files in specified folders only (no subfolders) |
| `/noninteractive` | No message boxes; auto-exit when done (batch/script use) |
| `/enableexitcode` | Set comparison result to process exit code |
| `/u` | Do not add to MRU (most recently used) list |
| `/x` | Close WinMerge if compared files are identical (file compare only) |
| `/xq` | Like /x but no message dialog |
| `/e` | Enable exit code behavior (legacy; prefer /enableexitcode) |
| `/minimize` | Start minimized |
| `/maximize` | Start maximized |
| `/noprefs` | Do not load/save registry preferences |

## Report output (/or)

```
WinMergeU leftpath rightpath /or reportpath
```

Combine with `/noninteractive` and `/minimize` for batch use. Report format via `/cfg ReportFiles/ReportType=N`:

| N | Format |
|---|--------|
| 0 | CSV |
| 1 | TSV |
| 2 | HTML (Simple) |
| 3 | XML |

Useful `/cfg` settings:

- `/cfg Settings/DiffContextV2=0` — hide matching lines (file compare)
- `/cfg Settings/ViewLineNumbers=1` — include line numbers (file compare)
- `/cfg Settings/DirViewExpandSubdirs=1` — expand all subfolders (folder compare)
- `/cfg ReportFiles/IncludeFileCmpReport=1` — include per-file comparison reports (folder compare)

## Comparison type (/t)

| Value | Description |
|-------|-------------|
| `Text` | Text file comparison (default) |
| `Table` | Table/CSV comparison |
| `Binary` | Binary file comparison |
| `Image` | Image comparison |
| `Webpage` | Web page comparison |
| `Folder` | Folder comparison (auto when paths are folders) |

## Binary comparison

```
WinMergeU file1 file2 /t Binary
```

Compares files byte-by-byte. Useful for executables, archives, or any non-text files.

## Image comparison

```
WinMergeU image1.png image2.png /t Image
```

Opens side-by-side image diff viewer. Supports PNG, JPG, BMP, GIF, etc.

## Table comparison

```
WinMergeU data1.csv data2.csv /t Table /table-delimiter ","
```

Compares tabular data with column alignment. Specify delimiter with `/table-delimiter`.

## Filters

WinMerge supports two filter mechanisms:

### 1. Inline file masks (/f)

Simple extension/folder filtering directly on command line:

```
WinMergeU left right /f "*.cs;*.xaml|!.git\;!node_modules\;!bin\;!obj\"
```

Syntax:
- `*.ext` — include files with extension
- `!*.ext` — exclude files with extension (since 2.16.19)
- `folder\` — include folder
- `!folder\` — exclude folder (since 2.16.19)
- `f: regexp` — match file names by regex (since 2.16.49)
- `f!: regexp` — exclude file names by regex (since 2.16.49)
- `d: regexp` — match folder names by regex (since 2.16.49)
- `d!: regexp` — exclude folder names by regex (since 2.16.49)
- `fe: expr` — file filter expression (since 2.16.49)
- `fe!: expr` — exclude file filter expression (since 2.16.49)
- Groups separated by `|` (AND), items within group separated by `;` (OR)

Examples:

```
# Include only C# and XAML files
WinMergeU left right /f "*.cs;*.xaml"

# Exclude .git and node_modules folders
WinMergeU left right /f "!.git\;!node_modules\"

# Include cpp/h files smaller than 1KB
WinMergeU left right /f "*.cpp;*.h|fe:Size < 1KB"
```

### 2. File filter files (.flt)

For complex multi-rule filtering, create a `.flt` file:

```
name: My Filter
desc: Exclude build artifacts and source control
def: include

f: \.obj$          ## Exclude object files
f: \.pdb$          ## Exclude debug symbols
d: \\\.git$        ## Exclude .git folders
d: \\bin$          ## Exclude bin folders
d: \\obj$          ## Exclude obj folders
```

Rules:
- `name:` / `desc:` — filter name and description
- `def: include` or `def: exclude` — filter mode
- `f:` / `f!:` — file match/exclude regex
- `d:` / `d!:` — directory match/exclude regex
- `fe:` / `fe!:` — file filter expression
- `de:` / `de!:` — directory filter expression
- `e:` / `e!:` — expression for both files and folders (since 2.16.56)
- `##` — comment delimiter
- Rules are case-insensitive

Apply via CLI: `WinMergeU left right /f "myfilter.flt"` or `WinMergeU left right /f "pf: My Filter"`

### .flt generation helper

Use `New-WMFilterFile` in winmerge-helpers.ps1 to generate .flt files programmatically:

```powershell
New-WMFilterFile -Path "C:\tmp\myfilter.flt" -Name "My Filter" `
    -Mode include -ExcludeExt "*.obj;*.pdb;*.dll" -ExcludeDirs ".git;bin;obj;node_modules"
```

## Diff options

| Param | Description |
|-------|-------------|
| `/ignorews` | Ignore whitespace differences |
| `/ignoreblanklines` | Ignore blank line differences |
| `/ignorecase` | Ignore case differences |
| `/ignoreeol` | Ignore EOL differences |
| `/ignorecodepage` | Ignore codepage differences |
| `/ignorecomments` | Ignore comment differences |

## Output / merge

| Param | Description |
|-------|-------------|
| `/o outputpath` | Save merged result to output path (implies merge mode) |
| `/or reportpath` | Output comparison report |
| `/unpacker name` | Use specified unpacker (e.g., for zip) |
| `/prediffer name` | Use specified prediffer |
| `/cp codepage` | Specify codepage |
| `/fileext ext` | Specify file extension for type detection |
| `/table-delimiter d` | Table delimiter character |

## Descriptions

| Param | Description |
|-------|-------------|
| `/dl leftdesc` | Left side description |
| `/dm middledesc` | Middle side description |
| `/dr rightdesc` | Right side description |
| `/al` `/am` `/ar` | Auto-load left/middle/right |

## Path rules

- `leftpath`, `middlepath`, `rightpath` must be same type (all files or all folders).
- WinMerge cannot compare a file to a folder.
- If a path is missing, WinMerge opens Select Files/Folders dialog.

## Three-way folder merge

```
WinMergeU folder1 folder2 folder3 -o destdir
```

- `folder1` is used as base.
- If no `-o destdir`, `folder3` is used as destination.

## Important caveats

- `/x` and `/xq` work for file compare but NOT fully for folder compare; use `/noninteractive` for folder compare automation.
- For large folders, comparison may take time; always use `Start-Process -Wait` (PowerShell) or `start /wait` (cmd) to capture exit code correctly.
- Exit code 2 can occur if a file is locked exclusively by another process.
- WinMerge 2.16.42 had a bug where exit code returned 2 for long folder comparisons; fixed in 2.16.44. Current install is 2.16.60.2.

## Batch example (cmd)

```cmd
start /wait "" "C:\Users\<YOUR_USERNAME>\AppData\Local\Programs\WinMerge\WinMergeU.exe" ^
  /r /u /noninteractive /enableexitcode ^
  /cfg "ReportFiles/ReportType=0" ^
  /or "C:\tmp\diff.csv" ^
  "D:\folderA" "D:\folderB"
echo %ERRORLEVEL%
```
