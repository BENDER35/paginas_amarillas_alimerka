// Alimerka Contact Search - Versión Java para Linux
// Busca datos de contacto y personas de referencia de Alimerka

import java.util.*;
import java.util.stream.Collectors;

public class AlimerkaContactSearch {

    // Datos simulados de Alimerka (en un escenario real, estos vendrían de una API o base de datos)
    private static final List<Sucursal> SUCURSALES = Arrays.asList(
            new Sucursal("01", "Alimerka El Corte Inglés", "Calle Alcalá, 28014 Madrid", "915 713 000", "madrid@alimerka.es"),
            new Sucursal("02", "Alimerka Plaza de Castilla", "Plaza de Castilla, 28046 Madrid", "915 713 001", "castilla@alimerka.es"),
            new Sucursal("03", "Alimerka Casa de Campo", "Paseo de la Virgen del Puerto, 28011 Madrid", "915 713 002", "casadecampo@alimerka.es")
    );

    private static final List<PersonaReferencia> PERSONAS = Arrays.asList(
            new PersonaReferencia("1", "María González", "Directora de RRHH", "maria.gonzalez@alimerka.es", "915 713 010"),
            new PersonaReferencia("2", "Luis Fernández", "Gerente Comercial", "luis.fernandez@alimerka.es", "915 713 011"),
            new PersonaReferencia("3", "Carlos Rodríguez", "Director de Marketing", "carlos.rodriguez@alimerka.es", "915 713 012"),
            new PersonaReferencia("4", "Ana Martínez", "Jefa de Atención al Cliente", "ana.martinez@alimerka.es", "915 713 013")
    );

    public record ResultadoBusqueda(String tipo, String nombre, String puesto, String direccion, String telefono, String email) {}

    public record Sucursal(String id, String nombre, String direccion, String telefono, String email) {}
    public record PersonaReferencia(String id, String nombre, String puesto, String email, String telefono) {}

    public static List<ResultadoBusqueda> buscarPorNombre(String nombre) {
        List<ResultadoBusqueda> resultados = new ArrayList<>();

        for (var p : PERSONAS) {
            if (p.nombre().toLowerCase().contains(nombre.toLowerCase())) {
                resultados.add(new ResultadoBusqueda("Persona", p.nombre(), p.puesto(), null, p.telefono(), p.email()));
            }
        }

        for (var s : SUCURSALES) {
            if (s.nombre().toLowerCase().contains(nombre.toLowerCase())) {
                resultados.add(new ResultadoBusqueda("Sucursal", s.nombre(), null, s.direccion(), s.telefono(), s.email()));
            }
        }

        return resultados;
    }

    public static List<ResultadoBusqueda> buscarPorEmail(String email) {
        List<ResultadoBusqueda> resultados = new ArrayList<>();

        for (var p : PERSONAS) {
            if (p.email().toLowerCase().contains(email.toLowerCase()) || p.email().equalsIgnoreCase(email)) {
                resultados.add(new ResultadoBusqueda("Persona", p.nombre(), p.puesto(), null, p.telefono(), p.email()));
            }
        }

        for (var s : SUCURSALES) {
            if (s.email().toLowerCase().contains(email.toLowerCase()) || s.email().equalsIgnoreCase(email)) {
                resultados.add(new ResultadoBusqueda("Sucursal", s.nombre(), null, s.direccion(), s.telefono(), s.email()));
            }
        }

        return resultados;
    }

    public static List<ResultadoBusqueda> listarTodos() {
        List<ResultadoBusqueda> resultados = new ArrayList<>();

        for (var s : SUCURSALES) {
            resultados.add(new ResultadoBusqueda("Sucursal", s.nombre(), null, s.direccion(), s.telefono(), s.email()));
        }
        for (var p : PERSONAS) {
            resultados.add(new ResultadoBusqueda("Persona", p.nombre(), p.puesto(), null, p.telefono(), p.email()));
        }
        return resultados;
    }

    public static void main(String[] args) {
        System.out.println("=== Alimerka - Búsqueda de Contactos y Personas de Referencia ===\n");

        String nombre = null;
        String email = null;
        boolean listar = false;

        for (int i = 0; i < args.length; i++) {
            switch (args[i]) {
                case "-n", "--nombre" -> {
                    nombre = args[++i];
                }
                case "-e", "--email" -> {
                    email = args[++i];
                }
                case "-l", "--listar" -> {
                    listar = true;
                }
            }
        }

        List<ResultadoBusqueda> resultados;

        if (listar) {
            resultados = listarTodos();
        } else if (nombre != null) {
            resultados = buscarPorNombre(nombre);
        } else if (email != null) {
            resultados = buscarPorEmail(email);
        } else {
            System.out.println("Uso: java AlimerkaContactSearch [-n|--nombre <nombre>] [-e|--email <email>] [-l|--listar]");
            System.exit(1);
            return; // para evitar warning
        }

        if (resultados.isEmpty()) {
            System.out.println("❌ No se encontraron resultados coincidentes.");
            System.exit(1);
        }

        System.out.println("--- Resultados (" + resultados.size() + ") ---");
        for (var r : resultados) {
            if ("Persona".equals(r.tipo())) {
                System.out.println("👤 " + r.nombre() + " - Puesto: " + r.puesto() + " - Tel: " + r.telefono() + " - Email: " + r.email());
            } else {
                System.out.println("🏪 " + r.nombre() + " - Dir: " + r.direccion() + " - Tel: " + r.telefono() + " - Email: " + r.email());
            }
        }
        System.out.println();
    }
}