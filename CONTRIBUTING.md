# Configuración del Mirror Bidireccional GitHub ↔ GitLab

## Paso 1: Crear el proyecto en GitLab
1. Ve a https://gitlab.com y crea un nuevo proyecto llamado `paginas_amarillas_alimerka`
2. Elige visibilidad `Public`
3. Sube o importa los archivos del repositorio

## Paso 2: Configurar el mirror automático

### Opción A: Usar el script de sincronización
```bash
cd /home/bender/Descargas/paginas_amarillas_alimerka

# Ejecutar el script de configuración
bash scripts/setup_git_mirror.sh

# Cuando se te pida el token, introduce tu token personal de GitLab
# Genera uno en: https://gitlab.com/profile/personal_access_tokens
# El token necesita permisos de repo

# Después, sincronizar
bash scripts/mirror_sync.sh
```

### Opción B: Configurar manually con git

```bash
# Agregar remote GitLab con token
git remote add gitlab https://TOKEN:@gitlab.com/BENDER35/paginas_amarillas_alimerka.git

# Configurar fetch y push mirrors
git config remote.gitlab.fetch '+refs/heads/*:refs/remotes/gitlab/*'
git config remote.gitlab.push '+refs/heads/*:refs/heads/*'

# Sincronizar GitHub → GitLab
git push gitlab master

# Sincronizar GitLab → GitHub
git fetch gitlab
git merge gitlab/master
git push origin master
```

## Paso 3: Configurar cron job para sincronización automática (opcional)
```bash
# Agregar a crontab para sincronizar cada hora
crontab -e

# Agregar línea:
0 * * * * /home/bender/Descargas/paginas_amarillas_alimerka/scripts/mirror_sync.sh >> /home/bender/Descargas/paginas_amarillas_alimerka/mirror.log 2>&1
```

## Estructura del repositorio
- `scripts/` - Scripts en Python, .NET y Java
- `docs/` - Documentación en 4 idiomas (es, en, eus, gl)
- `alimerka_contact_scripts.zip` - Release en ZIP
- `setup_git_mirror.sh` - Script de configuración de mirror
- `mirror_sync.sh` - Script de sincronización bidireccional
