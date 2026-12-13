# Verificación email + LinkedIn — paginas_amarillas_alimerka (v1.1.0, 2026-12-13)

Actualización masiva de la serie `paginas_amarillas_*`: búsqueda por correo y LinkedIn, verificación de correos e importación desde `sc_env_can (open)/enviados.json`.

- LinkedIn corporativo asignado: `https://www.linkedin.com/company/alimerka`
- Filas con LinkedIn tras la actualización: 0
- Correos con MX correcto en esta pasada: 0
- Correos importados desde enviados.json: 0

## Ficheros de datos

- Base creada desde el código: 7 correos (ana.martinez@alimerka.es, carlos.rodriguez@alimerka.es, casadecampo@alimerka.es, castilla@alimerka.es, luis.fernandez@alimerka.es, madrid@alimerka.es, maria.gonzalez@alimerka.es)

## Avisos

- Los contactos incrustados en el codigo son simulados. Marcados como simulados; sustituir por datos oficiales.
- Base de datos creada extrayendo los correos que ya constaban en el codigo (sin anadir ninguno nuevo).

## Idiomas de documentación

- es: `docs/es/README.md`
- en: `docs/en/README.md`
- eu: `docs/eus/README.md`
- ast: `docs/ast/README.md`

## Búsqueda por correo / LinkedIn

```bash
python3 buscar_contactos.py --email texto
python3 buscar_contactos.py --linkedin empresa
python3 buscar_contactos.py --con-email
python3 buscar_contactos.py --con-linkedin
```


Nota: `email_verificacion` = `ok_mx` (sintaxis + MX), `sintaxis_ok_sin_mx`, `sintaxis_invalida` o `sin_correo_publicado`. La titularidad de los correos importados desde enviados.json se infiere del localpart/dominio y debe confirmarse en la fuente oficial. No se han añadido perfiles personales de LinkedIn sin verificación concluyente.
