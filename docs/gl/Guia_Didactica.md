# Aliñeira de búsqueda de datos de contacto de Alimerka

## Contido
1. [Información xeral](#información-xeral)
2. [Instalación](#instalación)
3. [Uso básico](#uso-básicos)
4. [Búsqueda por nome](#búsqueda-por-nome)
5. [Búsqueda por email](#búsqueda-por-email)
6. [Listado completo](#listado-completo)
7. [Formato de saída](#formato-de-saída)
8. [Solución de problemas](#solución-de-problemas)

## 1. Información xeral
Este script busca datos de contacto e persoas de referencia de Alimerka, empresa de supermercados e distribución. O script ten tres versións:

- **Versión Python**: Multipлатaforma (Windows, Linux, macOS)
- **Versión .NET**: Optimizada para Windows
- **Versión Java**: Optimizada para Linux

## 2. Instalación

### Versión Python
```bash
# Non é necesaria instalación adicional se ten Python 3
python3 alimerka_search.py
```

### Versión .NET
```bash
# Requer .NET 8 SDK ou superior
dotnet run --project AlimerkaContactSearch.csproj
```

### Versión Java
```bash
# Requer JDK 17 ou superior
javac AlimerkaContactSearch.java
java AlimerkaContactSearch
```

## 3. Uso básico

### Modo listado (todos os contactos)
```bash
# Python
python3 alimerka_search.py -l

# .NET
dotnet run --project AlimerkaContactSearch.csproj -l

# Java
java AlimerkaContactSearch -l
```

### Búsqueda por nome
```bash
# Python
python3 alimerka_search.py -n "María González"

# .NET
dotnet run --project AlimerkaContactSearch.csproj -n "María González"

# Java
java AlimerkaContactSearch -n "María González"
```

### Búsqueda por email
```bash
# Python
python3 alimerka_search.py -e "maria.gonzalez@alimerka.es"

# .NET
dotnet run --project AlimerkaContactSearch.csproj -e "maria.gonzalez@alimerka.es"

# Java
java AlimerkaContactSearch -e "maria.gonzalez@alimerka.es"
```

## 4. Búsqueda por nome
O script busca coincidezas parciales e insensible a minúsculas e Maiúsculas.

**Exemplos:**
- `alimerka_search.py -n "Maria"` → encuentra "María González"
- `alimerka_search.py -n "Gonzalez"` → encuentra "María González"
- `alimerka_search.py -n "Alimerka"` → encuentra todas as sucursais

## 5. Búsqueda por email
Permite buscar por dirección de email exacta ou parcial.

**Exemplos:**
- `alimerka_search.py -e "maria.gonzalez@alimerka.es"` → encuentra a María González
- `alimerka_search.py -e "@alimerka.es"` → encontra todas as persoas de Alimerka

## 6. Listado completo
Mostra todos os contactos e persoas de referencia dispoñibles.

```bash
alimerka_search.py -l
```

**Resultado esperado:**
- 3 sucursais en Madrid
- 4 persoas de referencia (RRHH, Comercial, Marketing, Atención ao Cliente)

## 7. Formato de saída

### Texto (por defecto)
Mostra resultados formateados con íconos e colores.

### XML
```bash
alimerka_search.py -l -o xml
```

**XML exemplo:**
```xml
<personas>
  <persona>
    <nome>María González</nome>
    <puesto>Directora de RRHH</puesto>
    <email>maria.gonzalez@alimerka.es</email>
    <telefono>915 713 010</telefono>
  </persona>
</personas>
```

## 8. Solución de problemas

### Erros comúns
1. **`python3: command not found`** → Verifica a instalación de Python 3
2. **`dotnet: command not found`** → Instala o .NET SDK
3. **`java: command not found`** → Instala o JDK
4. **Non se atopan resultados** → Verifica a ortografía do nome ou email

### Problemas de conexión
- O script usa datos simulados; en medio real conéctarase coa API de Alimerka de veras
- Comprobar a conectividade de rede si se integra con fontes externas