# Alimerka kontaktu-search sarrera irekia

## Sariek
1. [Karetsana carateristika](#karetsana-carateristika)
2. [Pasangaritza](#pasangaritza)
3. [Gunearena](#gunearena)
4. [Izenbidalera](#izenbidalera)
5. [Email txertatzea](#email-txertatzea)
6. [Zenbaki zazkideak](#zenbaki-zazkideak)
7. [Ixura biderangakoa](#ixura-biderangakoa)
8. [Kobetekietan atalekoak](#kobetekietan-atalekoak)

## 1. Karetsana carateristika
Beste scriptu da Alimerka korporazio bere kontaktuekin eta atxerako gaindurien datak bilatzeko. Alimerka supermarket eta distribution erlako txartela da. Scriptu honetan три versão daude:

- **Python txartela**: Multipaplatforma (Windows, Linux, macOS)
- **.NET txartela**: Windows-etan ostatu-a
- **Java txartela**: Linux-etan ostatu-a

## 2. Pasangaritza

### Python txartela
```bash
# Argile txartelarik gabe Python 3 arte bada
python3 alimerka_search.py
```

### .NET txartela
```bash
# .NET 8 SDK edo ihenean ohartu
dotnet run --project AlimerkaContactSearch.csproj
```

### Java txartela
```bash
# JDK 17 edo ihenean ohartu
javac AlimerkaContactSearch.java
java AlimerkaContactSearch
```

## 3. Gunearena

### Zenbaki zazkideak kenarreko modu (modoa)
```bash
# Python
python3 alimerka_search.py -l

# .NET
dotnet run --project AlimerkaContactSearch.csproj -l

# Java
java AlimerkaContactSearch -l
```

### Izenbidalera buscatu
```bash
# Python
python3 alimerka_search.py -n "María González"

# .NET
dotnet run --project AlimerkaContactSearch.csproj -n "María González"

# Java
java AlimerkaContactSearch -n "María González"
```

### Email txertatzea
```bash
# Python
python3 alimerka_search.py -e "maria.gonzalez@alimerka.es"

# .NET
dotnet run --project AlimerkaContactSearch.csproj -e "maria.gonzalez@alimerka.es"

# Java
java AlimerkaContactSearch -e "maria.gonzalez@alimerka.es"
```

## 4. Izenbidalera buscatu
Scripta parziale eta maiuskulu-minuskulu ez azentu biziklekuan empate hartuz.

**Adibide:**
- `alimerka_search.py -n "Maria"` → "María González" aurkitu
- `alimerka_search.py -n "Gonzalez"` → "María González" aurkitu
- `alimerka_search.py -n "Alimerka"` → tuttean sucursal aurkitu

## 5. Email txertatzea
Email dirien emaldia edo parcial buscatu nahi den.

**Adibide:**
- `alimerka_search.py -e "maria.gonzalez@alimerka.es"` → Maria Gonzalez aurkitu
- `alimerka_search.py -e "@alimerka.es"` -> Alimerka gainduren guztiak aurkitu

## 6. Zenbaki zazkideak marraztu
Gero batzuek eta atxerako gainduriak marraztu nahi denean.

```bash
alimerka_search.py -l
**

**Ostena eskeuta:**
- 3 sucursal Madridan
- 4 atxerako gainduria (RRHH, Comercial, Marketing, Atención al Cliente)
```

## 7. Ixura biderangakoa

### tekstura ixura (defectoa)
Formatuak ikusten den bezeroak marrazten dituena zirik eta warnaekin.

### JSON ixura
```bash
alimerka_search.py -l -o json
```

**JSON ingurua:**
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

## 8. Kobetekietan atalekoak

###.Error eskertak komuneak
1. **`python3: command not found`** -> Python 3 pasabalidetasuna kokote
2. **`dotnet: command not found`** -> .NET SDK pasatzea
3. **`java: command not found`** -> JDK pasatzea
4. **Ez diren emaitzak aurkitu** -> Izen edo emailaren orthografia kokote kokote

### Kokapena konexioak
- Script Data-simulatutako erabiliz; prodaktik API-al definitiboan konektatuz
- boosting ingurune etxera konplexuan agarriz badituz, konexio nettas ozta
