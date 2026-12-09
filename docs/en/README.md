# Alimerka Contact Search Script

## Description
This script allows searching for Alimerka contact data and reference persons. Alimerka is a supermarket and distribution company. Works on Windows, Linux, and macOS.

## Features
- Search by person or branch name
- Search by email address
- List all contacts and reference persons
- Output format: text or JSON

## Available Versions

### Python Version (Cross-platform)
```bash
python3 alimerka_search.py
```

### .NET Version (Windows)
```bash
dotnet run --project AlimerkaContactSearch.csproj
```

### Java Version (Linux)
```bash
java AlimerkaContactSearch
```

## Usage

### Command-line Options

| Option | Description | Example |
|--------|-------------|---------|
| `-n --name` | Search by person or branch name | `python3 alimerka_search.py -n "Maria"` |
| `-e --email` | Search by email address | `python3 alimerka_search.py -e "email@alimerka.es"` |
| `-l --list` | List all contacts | `python3 alimerka_search.py -l` |
| `-o --output` | Output format (text or json) | `python3 alimerka_search.py -n "Luis" -o json` |

### Examples

**Search person by name:**
```bash
python3 alimerka_search.py -n "Maria Gonzalez"
```

**Search by email:**
```bash
python3 alimerka_search.py -e "maria.gonzalez@alimerka.es"
```

**List all contacts:**
```bash
python3 alimerka_search.py -l
```

**With .NET and JSON output:**
```bash
dotnet run --project AlimerkaContactSearch.csproj -n "Fernandez" -o json
```

**Java version:**
```bash
java AlimerkaContactSearch -n "Carlos"
```