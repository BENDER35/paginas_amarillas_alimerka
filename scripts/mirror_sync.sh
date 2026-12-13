#!/bin/bash
# Script de sincronización bidireccional GitHub ↔ GitLab
# Para que funcione, necesitas:
# 1. Tener un proyecto creado en GitLab
# 2. Tener un token personal de GitLab con permisos de repo
# 3. Ejecutar este script o configurar un cron job

set -e

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

REPO_DIR="/home/bender/Descargas/paginas_amarillas_alimerka"

echo -e "${GREEN}=== Mirror Sincronization Script ===${NC}\n"

cd "$REPO_DIR" || exit 1

# Verificar que estamos en un repositorio git
if [ ! -d ".git" ]; then
    echo -e "${YELLOW}Error: No se encuentra directorio .git${NC}"
    exit 1
fi

# Configurar remote GitHub si no existe
if ! git remote get-url origin > /dev/null 2>&1; then
    git remote add origin https://github.com/BENDER35/paginas_amarillas_alimerka.git
    echo -e "✓ Remote GitHub configurado"
fi

# Solicitar token GitLab si el remote no está configurado
if ! git remote get-url gitlab > /dev/null 2>&1; then
    echo -e "${YELLOW}Remote GitLab no configurado${NC}"
    read -p "Introduce tu token personal de GitLab: " GITLAB_TOKEN
    
    if [ -z "$GITLAB_TOKEN" ]; then
        echo -e "${YELLOW}Token vacío, se continuará solo con GitHub${NC}"
    else
        git remote add gitlab "https://gitlabci_token:${GITLAB_TOKEN}@gitlab.com/BENDER35/paginas_amarillas_alimerka.git"
        echo -e "✓ Remote GitLab configurado"
    fi
fi

if ! git remote get-url gitlab > /dev/null 2>&1; then
    echo -e "${YELLOW}GitLab no configurado. Sincronización solo con GitHub.${NC}"
    echo -e "Para configurar GitLab, ejecuta: git remote add gitlab <url-con-tu-token>"
    exit 1
fi

echo -e "\n${GREEN}Opciones de sincronización:${NC}"
echo "1. GitHub → GitLab (push mirror)"
echo "2. GitLab → GitHub (pull y push)"
echo "3. Ambos sentidos (bidireccional)"
echo "4. Salir"

read -p "Elige una opción (1-3): " option

case $option in
    1)
        echo -e "${GREEN}Sincronizando GitHub → GitLab...${NC}"
        git push gitlab master 2>&1 || echo -e "${YELLOW}Error en push a GitLab (puede que el proyecto no exista)${NC}"
        ;;
    2)
        echo -e "${GREEN}Sincronizando GitLab → GitHub...${NC}"
        git fetch gitlab 2>&1 || echo -e "${YELLOW}Error fetching from GitLab${NC}"
        git merge gitlab/master 2>&1 || echo -e "${YELLOW}Error merging${NC}"
        git push origin master 2>&1 || echo -e "${YELLOW}Error push a GitHub${NC}"
        ;;
    3)
        echo -e "${GREEN}Sincronización bidireccional...${NC}"
        # Push GitHub → GitLab
        echo -e "GitHub → GitLab..."
        git push gitlab master 2>&1 || echo -e "${YELLOW}Error push a GitLab${NC}"
        
        # Pull GitLab → GitHub
        echo -e "GitLab → GitHub..."
        git fetch gitlab 2>&1 || echo -e "${YELLOW}Error fetching from GitLab${NC}"
        git merge gitlab/master 2>&1 || echo -e "${YELLOW}Error merging from GitLab${NC}"
        git push origin master 2>&1 || echo -e "${YELLOW}Error push a GitHub${NC}"
        ;;
    *)
        echo -e "${YELLOW}Saliendo sin sincronizar${NC}"
        ;;
esac

echo -e "\n${GREEN}=== Sincronización completada ===${NC}"
