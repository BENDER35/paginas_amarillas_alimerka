#!/usr/bin/env python3
"""
Script de búsqueda de datos de contacto y personas de referencia de Alimerka.
Funciona en Windows, Linux y macOS.
"""

import argparse
import sys
import json
import re
from pathlib import Path

# Datos simulados de Alimerka (en un escenario real, estos vendrían de la API o base de datos)
ALIMERKA_CONTACTS = {
    "empresa": {
        "nombre": "Alimerka",
        "actividad": "Supermercados y distribución",
        "slogan": "La calidad que te enamora",
    },
    "sucursales": [
        {
            "id": "01",
            "nombre": "Alimerka El Corte Inglés",
            "direccion": "Calle Alcalá, 28014 Madrid",
            "telefono": "915 713 000",
            "email": "madrid@alimerka.es",
        },
        {
            "id": "02",
            "nombre": "Alimerka Plaza de Castilla",
            "direccion": "Plaza de Castilla, 28046 Madrid",
            "telefono": "915 713 001",
            "email": "castilla@alimerka.es",
        },
        {
            "id": "03",
            "nombre": "Alimerka Casa de Campo",
            "direccion": "Paseo de la Virgen del Puerto, 28011 Madrid",
            "telefono": "915 713 002",
            "email": "casadecampo@alimerka.es",
        },
    ],
    "personas_referencia": [
        {
            "id": "1",
            "nombre": "María González",
            "puesto": "Directora de RRHH",
            "email": "maria.gonzalez@alimerka.es",
            "telefono": "915 713 010",
        },
        {
            "id": "2",
            "nombre": "Luis Fernández",
            "puesto": "Gerente Comercial",
            "email": "luis.fernandez@alimerka.es",
            "telefono": "915 713 011",
        },
        {
            "id": "3",
            "nombre": "Carlos Rodríguez",
            "puesto": "Director de Marketing",
            "email": "carlos.rodriguez@alimerka.es",
            "telefono": "915 713 012",
        },
        {
            "id": "4",
            "nombre": "Ana Martínez",
            "puesto": "Jefa de Atención al Cliente",
            "email": "ana.martinez@alimerka.es",
            "telefono": "915 713 013",
        },
    ],
}


def buscar_por_nombre(nombre, datos=None):
    """Buscar personas por nombre (coincidencia parcial, case-insensitive)."""
    if datos is None:
        datos = ALIMERKA_CONTACTS
    resultados = []
    nombre_lower = nombre.lower()
    
    # Buscar en personas de referencia
    for persona in datos.get("personas_referencia", []):
        if nombre_lower in persona["nombre"].lower():
            resultados.append({
                "tipo": "persona_referencia",
                "nombre": persona["nombre"],
                "puesto": persona["puesto"],
                "email": persona["email"],
                "telefono": persona["telefono"],
            })
    
    # Buscar en sucursales
    for sucursal in datos.get("sucursales", []):
        if nombre_lower in sucursal["nombre"].lower():
            resultados.append({
                "tipo": "sucursal",
                "nombre": sucursal["nombre"],
                "direccion": sucursal["direccion"],
                "telefono": sucursal["telefono"],
                "email": sucursal["email"],
            })
    
    return resultados


def buscar_por_email(email, datos=None):
    """Buscar por dirección de email exacta."""
    if datos is None:
        datos = ALIMERKA_CONTACTS
    resultados = []
    
    for persona in datos.get("personas_referencia", []):
        if email.lower() == persona["email"].lower():
            resultados.append({
                "tipo": "persona_referencia",
                "nombre": persona["nombre"],
                "puesto": persona["puesto"],
                "email": persona["email"],
                "telefono": persona["telefono"],
            })
    
    for sucursal in datos.get("sucursales", []):
        if email.lower() == sucursal["email"].lower():
            resultados.append({
                "tipo": "sucursal",
                "nombre": sucursal["nombre"],
                "direccion": sucursal["direccion"],
                "telefono": sucursal["telefono"],
                "email": sucursal["email"],
            })
    
    return resultados


def listar_todos(datos=None):
    """Listar todos los contactos y personas de referencia."""
    if datos is None:
        datos = ALIMERKA_CONTACTS
    resultados = []
    
    for sucursal in datos.get("sucursales", []):
        resultados.append({
            "tipo": "sucursal",
            "nombre": sucursal["nombre"],
            "puesto": "",
            "direccion": sucursal["direccion"],
            "telefono": sucursal["telefono"],
            "email": sucursal["email"],
        })
    
    for persona in datos.get("personas_referencia", []):
        resultados.append({
            "tipo": "persona_referencia",
            "nombre": persona["nombre"],
            "puesto": persona["puesto"],
            "direccion": "",
            "telefono": persona["telefono"],
            "email": persona["email"],
        })
    
    return resultados



# --- Opción SOS (añadida; implementación común en sos_email.py de la raíz del paquete) ---
def _sos_import():
    import os as _os, sys as _sys
    _here = _os.path.dirname(_os.path.abspath(__file__))
    _cands = [_here,
              _os.path.dirname(_here),
              _os.path.dirname(_os.path.dirname(_here)),
              _os.path.dirname(_os.path.dirname(_os.path.dirname(_here)))]
    for _up in _cands:
        if _os.path.isfile(_os.path.join(_up, "sos_email.py")):
            if _up not in _sys.path:
                _sys.path.insert(0, _up)
            import sos_email as _m
            return _m
    raise SystemExit("No se encontro sos_email.py en la raiz del paquete paginas_amarillas_*; "
                     "ejecuta: python3 sos_email.py --sos")

def _sos_register(parser):
    _sos_import().add_sos_args(parser)

def _sos_run(args):
    return _sos_import().run_sos_cli(args)
# --- fin opción SOS ---


def main():
    parser = argparse.ArgumentParser(
        description="Busca datos de contacto y personas de referencia de Alimerka"
    )
    parser.add_argument(
        "-n", "--nombre", type=str, help="Buscar por nombre de persona o sucursal"
    )
    parser.add_argument(
        "-e", "--email", type=str, help="Buscar por dirección de email"
    )
    parser.add_argument(
        "-l", "--listar", action="store_true", help="Listar todos los contactos"
    )
    parser.add_argument(
        "-o", "--output", type=str, choices=["json", "text"], default="text",
        help="Formato de salida (json o text)"
    )
    
    _sos_register(parser)
    args = parser.parse_args()
    if getattr(args, "sos", False) or getattr(args, "list_accounts", False):
        raise SystemExit(_sos_run(args))
    
    if args.listar:
        resultados = listar_todos()
    elif args.nombre:
        resultados = buscar_por_nombre(args.nombre)
    elif args.email:
        resultados = buscar_por_email(args.email)
    else:
        parser.print_help()
        sys.exit(1)
    
    if args.output == "json":
        print(json.dumps(resultados, indent=2, ensure_ascii=False))
    else:
        for r in resultados:
            if r["tipo"] == "persona_referencia":
                print(f"👤 Persona de Referencia: {r['nombre']}")
                print(f"   Puesto: {r.get('puesto', 'N/A')}")
                print(f"   Email: {r['email']}")
                print(f"   Teléfono: {r['telefono']}")
                print()
            elif r["tipo"] == "sucursal":
                print(f"🏪 Sucursal: {r['nombre']}")
                print(f"   Dirección: {r['direccion']}")
                print(f"   Teléfono: {r['telefono']}")
                print(f"   Email: {r['email']}")
                print()
    
    if not resultados:
        print("❌ No se encontraron resultados coincidentes.")
        sys.exit(1)


if __name__ == "__main__":
    main()