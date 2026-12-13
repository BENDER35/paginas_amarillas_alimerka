#!/bin/bash
# Script para configurar mirror bidirectional entre GitHub y GitLab

# Colores para output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}=== Configurando mirror bidirectional GitHub ↔ GitLab ===${NC}\n"

# Verificar que estamos en el repositorio correcto
if [ ! -d ".git" ]; then
    echo -e "${YELLOW}Error: No se encuentra directorio .git${NC}"
    exit 1
fi

# Configurar remote GitHub (ya debe existir)
git remote set-url origin https://github.com/BENDER35/paginas_amarillas_alimerka.git 2>/dev/null
echo -e "✓ Remote GitHub configurado"

# Solicitar datos para GitLab
echo -e "\n${YELLOW}Para configurar GitLab, necesitarás un token personal acceso (PAT)${NC}"
echo -e "Genera uno en: https://gitlab.com/profile/personal_access_tokens"
read -p "Introduce tu token GitLab: " GITLAB_TOKEN

if [ -z "$GITLAB_TOKEN" ]; then
    echo -e "${YELLOW}Token vacío, se saltará la configuración de GitLab${NC}"
    exit 1
fi

# Agregar remote GitLab con token
git remote add gitlab "https://gitlabci_token:${GITLAB_TOKEN}@gitlab.com/BENDER35/paginas_amarillas_alimerka.git" 2>/dev/null

if [ $? -eq 0 ]; then
    echo -e "✓ Remote GitLab configurado"
    
    # Configurar fetch mirror
    git config remote.gitlab.fetch '+refs/*:refs/*'
    
    # Configurar push mirror a GitLab
    git config remote.gitlab.push '+refs/*:refs/*'
    
    # Configurar push mirror a GitHub
    git config remote.origin.push '+refs/*:refs/*'
    
    echo -e "✓ Mirrors configurados:"
    echo -e "  - GitHub → GitLab: push configurado"
    echo -e "  - GitLab → GitHub: push configurado"
else
    echo -e "${YELLOW}No se pudo configurar el remote GitLab${NC}"
    echo -e "Intenta crear el proyecto manualmente en GitLab y luego ejecuta este script nuevamente"
fi

echo -e "\n${GREEN}Configuración completada${NC}"
