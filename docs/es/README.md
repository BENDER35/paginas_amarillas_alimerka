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

---

## Aviso legal

- **Carácter no oficial:** Este proyecto es una iniciativa ciudadana e informativa, sin vinculación con la administración, organismo o empresa cuyos datos se recopilan. No es un canal oficial de atención ni de tramitación.
- **Veracidad y actualización:** Los datos proceden de fuentes públicas y oficiales cuando así se indica, pero pueden contener errores o quedar desactualizados sin previo aviso. Verifica siempre la información en la fuente oficial antes de cualquier uso oficial o relevante.
- **Datos personales:** Solo se incluyen datos de contacto públicos (cargos, teléfonos de centralita/servicios y webs institucionales). Si eres una persona afectada y quieres solicitar la corrección, actualización o eliminación de tus datos, abre un *issue* en este repositorio o contacta con la persona titular del proyecto. El tratamiento se realiza conforme al Reglamento (UE) 2016/679 (RGPD) y la Ley Orgánica 3/2018 (LOPDGDD).
- **Propiedad intelectual y reutilización:** El código se distribuye bajo la licencia indicada en `LICENSE`, si existe. Los datos y contenidos de terceros pertenecen a sus respectivos titulares y deben reutilizarse respetando las condiciones publicadas por cada fuente (por ejemplo, términos de *open data* o licencia ODbL cuando proceda).
- **Responsabilidad:** La persona autora no responde del uso que se haga de la información ni de los daños derivados de decisiones tomadas basándose en ella, ni de los contenidos de los sitios enlazados. El uso de este proyecto implica aceptar este aviso.
- **Emergencias y envío de currículums:** No utilices los teléfonos, correos electrónicos ni direcciones de este directorio para casos de emergencia ni para enviar tu currículum al departamento de recursos humanos de ningún organismo o empresa. En caso de emergencia llama al 112 o contacta directamente con el servicio oficial correspondiente, y para enviar tu currículum utiliza únicamente los canales oficiales de empleo de cada organismo o empresa. Este proyecto es solo un directorio informativo y no es un canal oficial de atención, tramitación ni selección de personal.

<!-- email-linkedin-v1.1.0 -->
## Búsqueda por correo y LinkedIn (v1.1.0, 2026-12-13)

Todas las bases de datos de esta serie aceptan búsqueda por correo electrónico y por cuenta de LinkedIn. Herramienta común sin dependencias:

```bash
python3 buscar_contactos.py --email texto
python3 buscar_contactos.py --linkedin empresa
python3 buscar_contactos.py --con-email
python3 buscar_contactos.py --con-linkedin
```

La columna `email_verificacion` indica el estado de cada correo (`ok_mx`, `sintaxis_ok_sin_mx`, `sintaxis_invalida`, `sin_correo_publicado`) y la columna `linkedin` contiene la página corporativa verificada cuando existe. Detalle por repositorio: `VERIFICACION_EMAIL_LINKEDIN_2026-12-13.md`.
