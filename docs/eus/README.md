# Alimerka kontaktu-search scriptu

## Deskribapena
Beste scriptu da, Alimerka korporazio bere kontaktuekin eta atxerako gaindurien datak bilatzeko. Alimerka supermarket eta distribution erlako txartela da. Windows, Linux eta macOS opera-solving bakarentzat funcionalts boltasun izatea.

## Lanbideak
- Izena edo sucursalen izen bat aurkitu
- Email dirua aurkitu
- Gero batzuek eta atxerako gainduriak marraztu
- IPAko batean edo JSON formatuan itxura

## Iruzkinak

### Orain komandoan dagoen opzioak

| Opcioa | Deskribapena | Adibide |
|--------|---------------|---------|
| `-n --izen` | Izena edo sucursalen izena aurkitu | `python3 alimerka_search.py -n "María"` |
| `-e --email` | Email diria aurkitu | `python3 alimerka_search.py -e "almerka@email.com"` |
| `-l --marraztu` | Gero guztiak marraztu | `python3 alimerka_search.py -l` |
| `-o --ipikoa` | Ixura biderangakoa (text edo JSON) | `python3 alimerka_search.py -n "Luis" -o json` |

### Adibide

**Izena bidez gaindura aurkitu:**
```bash
python3 alimerka_search.py -n "María González"
```

**Email bidez:**
```bash
python3 alimerka_search.py -e "maria.gonzalez@alimerka.es"
```

**Gero guztiak marraztu:**
```bash
python3 alimerka_search.py -l
```

**JSON iraupenarekin:**
```bash
dotnet run --project AlimerkaContactSearch.csproj -n "Fernandez" -o json
```

**Java-barniz:**
```bash
java AlimerkaContactSearch -n "Carlos"
```