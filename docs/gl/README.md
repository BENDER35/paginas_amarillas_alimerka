# Script de búsqueda de datos de contacto de Alimerka

## Descripción
Este script permite buscar datos de contacto e persoas de referencia de Alimerka, empresa de supermercados e distribución. Funciona en Windows, Linux e macOS.

## Características
- Buscar por nome de persoa ou sucursal
- Buscar por dirección de email
- Listar todos os contactos e persoas de referência
- Formato de saída: texto ou XML

## Versións dispoñibles

### Versión Python (Multipлатaforma)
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

### Opcións de liña de mandamento

| Opción | Descripción | Exemplo |
|--------|-------------|---------|
| `-n --nome` | Buscar por nome de persoa ou sucursal | `python3 alimerka_search.py -n "María"` |
| `-e --email` | Buscar por dirección de email | `python3 alimerka_search.py -e "almerka@email.com"` |
| `-l --listar` | Listar todos os contactos | `python3 alimerka_search.py -l` |
| `-o --saída` | Formato de saída (text ou xml) | `python3 alimerka_search.py -n "Luis" -o json` |

### Exemplos

**Buscar persoa por nome:**
```bash
python3 alimerka_search.py -n "María González"
```

**Buscar por email:**
```bash
python3 alimerka_search.py -e "maria.gonzalez@alimerka.es"
```

**Listar todos os contactos:**
```bash
python3 alimerka_search.py -l
```

**Co saída JSON co .NET:**
```bash
dotnet run --project AlimerkaContactSearch.csproj -n "Fernandez" -o json
```

**Versión Java:**
```bash
java AlimerkaContactSearch -n "Carlos"
```