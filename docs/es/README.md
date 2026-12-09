# Script de Búsqueda de Datos de Contacto de Alimerka

## Descripción
Este script permite buscar datos de contacto y personas de referencia de Alimerka, una empresa de supermercados y distribución. Funciona en Windows, Linux y macOS.

## Características
- Buscar por nombre de persona o sucursal
- Buscar por dirección de email
- Listar todos los contactos y personas de referencia
- Formato de salida: texto o JSON

## Versiones Disponibles

### Versión Python (Multiplataforma)
```bash
python3 alimerka_search.py
```

### Versión .NET (Windows)
```bash
dotnet run --project AlimerkaContactSearch.csproj
```

### Versión Java (Linux)
```bash
java AlimerkaContactSearch
```

## Uso

### Opciones de línea de comandos

| Opción | Descripción | Ejemplo |
|--------|-------------|---------|
| `-n --nombre` | Buscar por nombre de persona o sucursal | `python3 alimerka_search.py -n "María"` |
| `-e --email` | Buscar por dirección de email | `python3 alimerka_search.py -e "almerka@email.com"` |
| `-l --listar` | Listar todos los contactos | `python3 alimerka_search.py -l` |
| `-o --output` | Formato de salida (text o json) | `python3 alimerka_search.py -n "Luis" -o json` |

### Ejemplos

**Buscar persona por nombre:**
```bash
python3 alimerka_search.py -n "María González"
```

**Buscar por email:**
```bash
python3 alimerka_search.py -e "maria.gonzalez@alimerka.es"
```

**Listar todos los contactos:**
```bash
python3 alimerka_search.py -l
```

**Con salida JSON:**
```bash
dotnet run --project AlimerkaContactSearch.csproj -n "Fernández" -o json
```

**Versión Java:**
```bash
java AlimerkaContactSearch -n "Carlos"
```