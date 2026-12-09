# Guía Didáctica del Script de Búsqueda de Alimerka

## Tabla de Contenidos
1. [Información General](#información-general)
2. [Instalación](#instalación)
3. [Uso Básico](#uso-básico)
4. [Búsqueda por Nombre](#búsqueda-por-nombre)
5. [Búsqueda por Email](#búsqueda-por-email)
6. [Listado Completo](#listado-completo)
7. [Formato de Salida](#formato-de-salida)
8. [Solución de Problemas](#solución-de-problemas)

## 1. Información General
Este script busca datos de contacto y personas de referencia de Alimerka, una empresa de supermercados y distribución con presencia en Madrid. El script está disponible en tres versiones:

- **Versión Python**: Multiplataforma (Windows, Linux, macOS)
- **Versión .NET**: Optimizada para Windows
- **Versión Java**: Optimizada para Linux

## 2. Instalación

### Versión Python
```bash
# No requiere instalación adicional si tienes Python 3
python3 alimerka_search.py
```

### Versión .NET
```bash
# Requiere .NET 8 SDK o superior
dotnet run --project AlimerkaContactSearch.csproj
```

### Versión Java
```bash
# Requiere JDK 17 o superior
javac AlimerkaContactSearch.java
java AlimerkaContactSearch
```

## 3. Uso Básico

### Modo Listado (todos los contactos)
```bash
# Python
python3 alimerka_search.py -l

# .NET
dotnet run --project AlimerkaContactSearch.csproj -l

# Java
java AlimerkaContactSearch -l
```

### Búsqueda por Nombre
```bash
# Python
python3 alimerka_search.py -n "María González"

# .NET
dotnet run --project AlimerkaContactSearch.csproj -n "María González"

# Java
java AlimerkaContactSearch -n "María González"
```

### Búsqueda por Email
```bash
# Python
python3 alimerka_search.py -e "maria.gonzalez@alimerka.es"

# .NET
dotnet run --project AlimerkaContactSearch.csproj -e "maria.gonzalez@alimerka.es"

# Java
java AlimerkaContactSearch -e "maria.gonzalez@alimerka.es"
```

## 4. Búsqueda por Nombre
El script busca coincidencias parciales e insensibles a mayúsculas/minúsculas.

**Ejemplos:**
- `alimerka_search.py -n "Maria"` → encuentra "María González"
- `alimerka_search.py -n "Gonzalez"` → encuentra "María González"
- `alimerka_search.py -n "Alimerka"` → encuentra todas las sucursales

## 5. Búsqueda por Email
Permite buscar dirección de email exacta o parcial.

**Ejemplos:**
- `alimerka_search.py -e "maria.gonzalez@alimerka.es"` → encuentra a María González
- `alimerka_search.py -e "@alimerka.es"` → encuentra todas las personas de Alimerka

## 6. Listado Completo
Muestra todos los contactos y personas de referencia disponibles.

```bash
alimerka_search.py -l
```

**Resultado esperado:**
- 3 sucursales en Madrid
- 4 personas de referencia (RRHH, Comercial, Marketing, Atención al Cliente)

## 7. Formato de Salida

### Formato Texto (por defecto)
Muestra resultados formateados con íconos y colores.

### Formato JSON
```bash
alimerka_search.py -l -o json
```

**Ejemplo JSON:**
```json
[
  {
    "tipo": "sucursal",
    "nombre": "Alimerka El Corte Inglés",
    "puesto": "",
    "direccion": "Calle Alcalá, 28014 Madrid",
    "telefono": "915 713 000",
    "email": "madrid@alimerka.es"
  }
]
```

## 8. Solución de Problemas

### Errores Comunes
1. **`python3: command not found`** → Verificar instalación de Python 3
2. **`dotnet: command not found`** → Instalar .NET SDK
3. **`java: command not found`** → Instalar JDK
4. **No se encontraron resultados** → Verificar ortografía del nombre o email

### Problemas de Conexión
- El script usa datos simulados; en producción conectaría con API real de Alimerka
- Verificar conectividad de red si se integra con fuentes externas