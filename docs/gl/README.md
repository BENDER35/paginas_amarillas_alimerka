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

---

## Aviso legal

- **Carácter non oficial:** Este proxecto é unha iniciativa cidadá e informativa, sen vinculación coa administración, organismo ou empresa da que se recollen os datos. Non é unha canle oficial de atención nin de tramitación.
- **Veracidade e actualización:** Os datos proceden de fontes públicas e oficiais cando así se indica, pero poden conter erros ou quedar desactualizados sen previo aviso. Verifica sempre a información na fonte oficial antes de calquera uso oficial ou relevante.
- **Datos persoais:** Só se inclúen datos de contacto públicos (cargos, teléfonos de centraliña/servizos e webs institucionais). Se es unha persoa afectada e queres solicitar a corrección, actualización ou eliminación dos teus datos, abre unha *issue* neste repositorio ou contacta coa persoa titular do proxecto. O tratamento realízase conforme ao Regulamento (UE) 2016/679 (RGPD) e á Lei Orgánica 3/2018 (LOPDGDD).
- **Propiedade intelectual e reutilización:** O código distribúese baixo a licenza indicada en `LICENSE`, se existe. Os datos e contidos de terceiros pertencen aos seus respectivos titulares e deben reutilizarse respectando as condicións publicadas por cada fonte (por exemplo, termos de *open data* ou licenza ODbL cando proceda).
- **Responsabilidade:** A persoa autora non responde do uso que se faga da información nin dos danos derivados de decisións tomadas baseándose nela, nin dos contidos dos sitios enlazados. O uso deste proxecto implica aceptar este aviso.
- **Emerxencias e envío de currículums:** Non utilices os teléfonos, correos electrónicos nin enderezos deste directorio para casos de emerxencia nin para enviar o teu currículum ao departamento de recursos humanos de ningún organismo nin empresa. Nun caso de emerxencia chama ao 112 ou contacta directamente co servizo oficial correspondente, e para enviar o teu currículum utiliza unicamente as canles oficiais de emprego de cada organismo ou empresa. Este proxecto é só un directorio informativo e non é unha canle oficial de atención, tramitación nin selección de persoal.
