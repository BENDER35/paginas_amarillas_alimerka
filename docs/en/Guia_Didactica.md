# Alimerka Script User Guide

## Table of Contents
1. [Overview](#overview)
2. [Installation](#installation)
3. [Basic Usage](#basic-usage)
4. [Name Search](#name-search)
5. [Email Search](#email-search)
6. [Full Listing](#full-listing)
7. [Output Format](#output-format)
8. [Troubleshooting](#troubleshooting)

## 1. Overview
This script searches for Alimerka contact data and reference persons. Alimerka is a supermarket and distribution company. The script is available in three versions:

- **Python Version**: Cross-platform (Windows, Linux, macOS)
- **.NET Version**: Optimized for Windows
- **Java Version**: Optimized for Linux

## 2. Installation

### Python Version
```bash
# No additional installation needed if you have Python 3
python3 alimerka_search.py
```

### .NET Version
```bash
# Requires .NET 8 SDK or later
dotnet run --project AlimerkaContactSearch.csproj
```

### Java Version
```bash
# Requires JDK 17 or later
javac AlimerkaContactSearch.java
java AlimerkaContactSearch
```

## 3. Basic Usage

### Listing Mode (all contacts)
```bash
# Python
python3 alimerka_search.py -l

# .NET
dotnet run --project AlimerkaContactSearch.csproj -l

# Java
java AlimerkaContactSearch -l
```

### Search by Name
```bash
# Python
python3 alimerka_search.py -n "Maria Gonzalez"

# .NET
dotnet run --project AlimerkaContactSearch.csproj -n "Maria Gonzalez"

# Java
java AlimerkaContactSearch -n "Maria Gonzalez"
```

### Search by Email
```bash
# Python
python3 alimerka_search.py -e "maria.gonzalez@alimerka.es"

# .NET
dotnet run --project AlimerkaContactSearch.csproj -e "maria.gonzalez@alimerka.es"

# Java
java AlimerkaContactSearch -e "maria.gonzalez@alimerka.es"
```

## 4. Name Search
The script performs partial, case-insensitive matching.

**Examples:**
- `alimerka_search.py -n "Maria"` → finds "Maria Gonzalez"
- `alimerka_search.py -n "Gonzalez"` → finds "Maria Gonzalez"
- `alimerka_search.py -n "Alimerka"` → finds all branches

## 5. Email Search
Allows searching by exact or partial email address.

**Examples:**
- `alimerka_search.py -e "maria.gonzalez@alimerka.es"` → finds Maria Gonzalez
- `alimerka_search.py -e "@alimerka.es"` → finds all Alimerka persons

## 6. Full Listing
Displays all available contacts and reference persons.

```bash
alimerka_search.py -l
```

**Expected Output:**
- 3 branches in Madrid
- 4 reference persons (HR, Commercial, Marketing, Customer Service)

## 7. Output Format

### Text Format (default)
Displays formatted results with icons and colors.

### JSON Format
```bash
alimerka_search.py -l -o json
```

**JSON Example:**
```json
[
  {
    "tipo": "branch",
    "name": "Alimerka El Corte Ingles",
    "position": "",
    "address": "Calle Alcala, 28014 Madrid",
    "phone": "915 713 000",
    "email": "madrid@alimerka.es"
  }
]
```

## 8. Troubleshooting

### Common Errors
1. **`python3: command not found`** → Check Python 3 installation
2. **`dotnet: command not found`** → Install .NET SDK
3. **`java: command not found`** → Install JDK
4. **No results found** → Check name or email spelling

### Connection Issues
- Script uses simulated data; in production would connect to real Alimerka API
- Check network connectivity if integrating with external sources