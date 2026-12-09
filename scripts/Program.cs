using System;
using System.Collections.Generic;
using System.Linq;

namespace AlimerkaContactSearch;

class Program
{
    // Datos simulados de Alimerka (en un escenario real, estos vendrían de una API o base de datos)
    static readonly List<Sucursal> sucursales = new()
    {
        new Sucursal { Id = "01", Nombre = "Alimerka El Corte Inglés", Direccion = "Calle Alcalá, 28014 Madrid", Telefono = "915 713 000", Email = "madrid@alimerka.es" },
        new Sucursal { Id = "02", Nombre = "Alimerka Plaza de Castilla", Direccion = "Plaza de Castilla, 28046 Madrid", Telefono = "915 713 001", Email = "castilla@alimerka.es" },
        new Sucursal { Id = "03", Nombre = "Alimerka Casa de Campo", Direccion = "Paseo de la Virgen del Puerto, 28011 Madrid", Telefono = "915 713 002", Email = "casadecampo@alimerka.es" }
    };

    static readonly List<PersonaReferencia> personas = new()
    {
        new PersonaReferencia { Id = "1", Nombre = "María González", Puesto = "Directora de RRHH", Email = "maria.gonzalez@alimerka.es", Telefono = "915 713 010" },
        new PersonaReferencia { Id = "2", Nombre = "Luis Fernández", Puesto = "Gerente Comercial", Email = "luis.fernandez@alimerka.es", Telefono = "915 713 011" },
        new PersonaReferencia { Id = "3", Nombre = "Carlos Rodríguez", Puesto = "Director de Marketing", Email = "carlos.rodriguez@alimerka.es", Telefono = "915 713 012" },
        new PersonaReferencia { Id = "4", Nombre = "Ana Martínez", Puesto = "Jefa de Atención al Cliente", Email = "ana.martinez@alimerka.es", Telefono = "915 713 013" }
    };

    static int Main(string[] args)
    {
        var nombre = args.FirstOrDefault(a => a.StartsWith("-n") || a.StartsWith("--nombre"));
        var email = args.FirstOrDefault(a => a.StartsWith("-e") || a.StartsWith("--email"));
        var listar = args.Contains("-l") || args.Contains("--listar");
        var output = args.FirstOrDefault(a => a.StartsWith("-o") || a.StartsWith("--output"));

        string? nombreValor = null;
        string? emailValor = null;
        string? outputValor = "text";

        if (nombre != null)
        {
            var idx = Array.IndexOf(args, nombre);
            if (idx >= 0 && idx + 1 < args.Length)
                nombreValor = args[idx + 1];
        }

        if (email != null)
        {
            var idx = Array.IndexOf(args, email);
            if (idx >= 0 && idx + 1 < args.Length)
                emailValor = args[idx + 1];
        }

        if (output != null)
        {
            var idx = Array.IndexOf(args, output);
            if (idx >= 0 && idx + 1 < args.Length)
                outputValor = args[idx + 1];
        }

        Console.WriteLine("=== Alimerka - Búsqueda de Contactos y Personas de Referencia ===\n");

        List<ResultadoBusqueda> resultados = new();

        if (listar)
        {
            foreach (var s in sucursales)
                resultados.Add(new ResultadoBusqueda { Tipo = "Sucursal", Nombre = s.Nombre, Direccion = s.Direccion, Telefono = s.Telefono, Email = s.Email });
            foreach (var p in personas)
                resultados.Add(new ResultadoBusqueda { Tipo = "Persona", Nombre = p.Nombre, Puesto = p.Puesto, Telefono = p.Telefono, Email = p.Email });
        }
        else if (!string.IsNullOrEmpty(nombreValor))
        {
            foreach (var p in personas)
            {
                if (p.Nombre.IndexOf(nombreValor, StringComparison.OrdinalIgnoreCase) >= 0)
                    resultados.Add(new ResultadoBusqueda { Tipo = "Persona", Nombre = p.Nombre, Puesto = p.Puesto, Telefono = p.Telefono, Email = p.Email });
            }
            foreach (var s in sucursales)
            {
                if (s.Nombre.IndexOf(nombreValor, StringComparison.OrdinalIgnoreCase) >= 0)
                    resultados.Add(new ResultadoBusqueda { Tipo = "Sucursal", Nombre = s.Nombre, Direccion = s.Direccion, Telefono = s.Telefono, Email = s.Email });
            }
        }
        else if (!string.IsNullOrEmpty(emailValor))
        {
            foreach (var p in personas)
            {
                if (p.Email.IndexOf(emailValor, StringComparison.OrdinalIgnoreCase) >= 0)
                    resultados.Add(new ResultadoBusqueda { Tipo = "Persona", Nombre = p.Nombre, Puesto = p.Puesto, Telefono = p.Telefono, Email = p.Email });
            }
            foreach (var s in sucursales)
            {
                if (s.Email.IndexOf(emailValor, StringComparison.OrdinalIgnoreCase) >= 0)
                    resultados.Add(new ResultadoBusqueda { Tipo = "Sucursal", Nombre = s.Nombre, Direccion = s.Direccion, Telefono = s.Telefono, Email = s.Email });
            }
        }
        else
        {
            Console.WriteLine("Uso: AlimerkaContactSearch [-n|--nombre <nombre>] [-e|--email <email>] [-l|--listar] [-o|--output <text|json>]");
            return 1;
        }

        if (resultados.Count == 0)
        {
            Console.WriteLine("❌ No se encontraron resultados coincidentes.");
            return 1;
        }

        Console.WriteLine($"--- Resultados ({resultados.Count}) ---");
        foreach (var r in resultados)
        {
            if (r.Tipo == "Persona")
                Console.WriteLine($"👤 {r.Nombre} - Puesto: {r.Puesto} - Tel: {r.Telefono} - Email: {r.Email}");
            else
                Console.WriteLine($"🏪 {r.Nombre} - Dir: {r.Direccion} - Tel: {r.Telefono} - Email: {r.Email}");
            Console.WriteLine();
        }

        return 0;
    }
}

class Sucursal
{
    public string Id { get; set; }
    public string Nombre { get; set; }
    public string Direccion { get; set; }
    public string Telefono { get; set; }
    public string Email { get; set; }
}

class PersonaReferencia
{
    public string Id { get; set; }
    public string Nombre { get; set; }
    public string Puesto { get; set; }
    public string Email { get; set; }
    public string Telefono { get; set; }
}

class ResultadoBusqueda
{
    public string Tipo { get; set; }
    public string Nombre { get; set; }
    public string Puesto { get; set; }
    public string Direccion { get; set; }
    public string Telefono { get; set; }
    public string Email { get; set; }
}