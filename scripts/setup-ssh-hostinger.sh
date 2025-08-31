#!/bin/bash

# Script de Configuración SSH para Hostinger - Kuchiuyas
# Vincula automáticamente los repositorios con el hosting

set -e

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}🔐 Configuración SSH Automática - Hostinger + GitHub${NC}"
echo "========================================================"

# Configuración por defecto
HOSTINGER_HOST=""
HOSTINGER_USER=""
HOSTINGER_PORT="65002"
GITHUB_USER="panacea-icono"
REPO_MAIN="kuchiuyas"
REPO_SECONDARY="kuchiuyasM"
WEB_ROOT="~/domains/kuchiuyas.com/public_html/wp-content/themes/kuchiuyas-theme"

# Función para obtener configuración
get_config() {
    echo -e "${YELLOW}📋 Configuración SSH para Hostinger${NC}"
    
    read -p "Hostname/IP del servidor Hostinger: " HOSTINGER_HOST
    read -p "Usuario SSH: " HOSTINGER_USER
    read -p "Puerto SSH [65002]: " input_port
    HOSTINGER_PORT=${input_port:-65002}
    
    read -p "Usuario de GitHub [panacea-icono]: " input_github
    GITHUB_USER=${input_github:-panacea-icono}
    
    read -p "Ruta del tema en WordPress [${WEB_ROOT}]: " input_webroot
    WEB_ROOT=${input_webroot:-$WEB_ROOT}
    
    echo ""
    echo -e "${GREEN}✅ Configuración capturada:${NC}"
    echo "  Host: $HOSTINGER_HOST"
    echo "  Usuario: $HOSTINGER_USER"
    echo "  Puerto: $HOSTINGER_PORT"
    echo "  GitHub: $GITHUB_USER"
    echo "  Web Root: $WEB_ROOT"
    echo ""
}

# Función para generar clave SSH
generate_ssh_key() {
    echo -e "${YELLOW}🔑 Generando clave SSH...${NC}"
    
    # Crear directorio .ssh si no existe
    mkdir -p ~/.ssh
    chmod 700 ~/.ssh
    
    # Generar clave SSH
    if [ ! -f ~/.ssh/hostinger_key ]; then
        ssh-keygen -t rsa -b 4096 -C "kuchiuyas@hostinger.com" -f ~/.ssh/hostinger_key -N ""
        echo -e "${GREEN}✅ Clave SSH generada${NC}"
    else
        echo -e "${YELLOW}⚠️  Clave SSH ya existe${NC}"
    fi
    
    # Configurar permisos
    chmod 600 ~/.ssh/hostinger_key
    chmod 644 ~/.ssh/hostinger_key.pub
    
    # Mostrar clave pública
    echo -e "${BLUE}📋 Clave pública SSH:${NC}"
    cat ~/.ssh/hostinger_key.pub
    echo ""
}

# Función para configurar SSH config
setup_ssh_config() {
    echo -e "${YELLOW}⚙️  Configurando SSH config...${NC}"
    
    # Crear o actualizar archivo de configuración SSH
    cat >> ~/.ssh/config << EOF

# Configuración para Hostinger - Kuchiuyas
Host hostinger-kuchiuyas
    HostName $HOSTINGER_HOST
    User $HOSTINGER_USER
    Port $HOSTINGER_PORT
    IdentityFile ~/.ssh/hostinger_key
    IdentitiesOnly yes
    ServerAliveInterval 60
    ServerAliveCountMax 3
EOF
    
    chmod 600 ~/.ssh/config
    echo -e "${GREEN}✅ Configuración SSH creada${NC}"
}

# Función para probar conexión SSH
test_ssh_connection() {
    echo -e "${YELLOW}🔍 Probando conexión SSH...${NC}"
    
    if ssh -o ConnectTimeout=10 -o BatchMode=yes hostinger-kuchiuyas "echo 'Conexión SSH exitosa'" 2>/dev/null; then
        echo -e "${GREEN}✅ Conexión SSH establecida${NC}"
        return 0
    else
        echo -e "${RED}❌ Error en conexión SSH${NC}"
        echo "Verifica:"
        echo "  1. SSH habilitado en Hostinger"
        echo "  2. Hostname, usuario y puerto correctos"
        echo "  3. Firewall del servidor"
        return 1
    fi
}

# Función para configurar Git en el servidor
setup_git_on_server() {
    echo -e "${YELLOW}📁 Configurando Git en el servidor...${NC}"
    
    ssh hostinger-kuchiuyas << 'EOF'
# Crear directorio para el tema si no existe
mkdir -p ~/domains/kuchiuyas.com/public_html/wp-content/themes/

# Navegar al directorio
cd ~/domains/kuchiuyas.com/public_html/wp-content/themes/

# Verificar si ya existe el repositorio
if [ -d "kuchiuyas-theme" ]; then
    echo "Repositorio ya existe, actualizando..."
    cd kuchiuyas-theme
    git fetch --all
    git reset --hard origin/main
else
    echo "Clonando repositorio..."
    git clone git@github.com:panacea-icono/kuchiuyas.git kuchiuyas-theme
    cd kuchiuyas-theme
fi

# Configurar Git
git config user.name "Kuchiuyas Deploy"
git config user.email "deploy@kuchiuyas.com"

# Verificar estado
git status
git remote -v
EOF
    
    echo -e "${GREEN}✅ Git configurado en el servidor${NC}"
}

# Función para configurar GitHub Actions
setup_github_actions() {
    echo -e "${YELLOW}🔄 Configurando GitHub Actions...${NC}"
    
    # Crear archivo de configuración para GitHub Actions
    cat > .github/workflows/deploy-hostinger.yml << EOF
name: Deploy to Hostinger
on:
  push:
    branches: ["main", "master"]
  workflow_dispatch:

jobs:
  deploy:
    runs-on: ubuntu-latest
    name: Deploy to Hostinger via SSH
    
    steps:
      - name: Checkout code
        uses: actions/checkout@v4
        with:
          submodules: recursive
          token: \${{ secrets.GITHUB_TOKEN }}
      
      - name: Deploy to Hostinger
        uses: appleboy/ssh-action@v1.0.3
        with:
          host: \${{ secrets.HOSTINGER_HOST }}
          username: \${{ secrets.HOSTINGER_USER }}
          key: \${{ secrets.HOSTINGER_SSH_KEY }}
          port: \${{ secrets.HOSTINGER_PORT }}
          script: |
            cd \${{ secrets.WEB_ROOT }}
            git fetch --all
            git reset --hard origin/main
            if [ -f ".gitmodules" ]; then
              git submodule sync --recursive
              git submodule update --init --recursive
            fi
            find . -type d -exec chmod 755 {} \;
            find . -type f -exec chmod 644 {} \;
            echo "Despliegue completado: \$(date)" >> /tmp/kuchiuyas-deploy.log
EOF
    
    echo -e "${GREEN}✅ Workflow de GitHub Actions creado${NC}"
    echo ""
    echo -e "${YELLOW}📋 Secretos necesarios en GitHub:${NC}"
    echo "  HOSTINGER_HOST: $HOSTINGER_HOST"
    echo "  HOSTINGER_USER: $HOSTINGER_USER"
    echo "  HOSTINGER_PORT: $HOSTINGER_PORT"
    echo "  HOSTINGER_SSH_KEY: (contenido de ~/.ssh/hostinger_key)"
    echo "  WEB_ROOT: $WEB_ROOT"
    echo ""
}

# Función para crear archivo de configuración
create_config_file() {
    echo -e "${YELLOW}📝 Creando archivo de configuración...${NC}"
    
    cat > config/hostinger.env << EOF
# Configuración SSH para Hostinger - Kuchiuyas
HOSTINGER_HOST=$HOSTINGER_HOST
HOSTINGER_USER=$HOSTINGER_USER
HOSTINGER_PORT=$HOSTINGER_PORT
GITHUB_USER=$GITHUB_USER
REPO_MAIN=$REPO_MAIN
REPO_SECONDARY=$REPO_SECONDARY
WEB_ROOT=$WEB_ROOT

# Comandos útiles
SSH_CONNECT=ssh hostinger-kuchiuyas
GIT_CLONE=git clone git@github.com:$GITHUB_USER/$REPO_MAIN.git
EOF
    
    echo -e "${GREEN}✅ Archivo de configuración creado: config/hostinger.env${NC}"
}

# Función para mostrar instrucciones finales
show_final_instructions() {
    echo ""
    echo -e "${GREEN}🎉 Configuración SSH completada!${NC}"
    echo "=========================================="
    echo ""
    echo -e "${YELLOW}📋 Próximos pasos:${NC}"
    echo "1. Agregar la clave pública a GitHub:"
    echo "   - Ve a GitHub > Settings > SSH and GPG keys"
    echo "   - Haz clic en 'New SSH key'"
    echo "   - Pega la clave pública mostrada arriba"
    echo ""
    echo "2. Configurar secretos en GitHub Actions:"
    echo "   - Ve a tu repositorio > Settings > Secrets and variables > Actions"
    echo "   - Agrega los secretos mostrados arriba"
    echo ""
    echo "3. Probar conexión:"
    echo "   ssh hostinger-kuchiuyas"
    echo ""
    echo "4. Hacer push para probar despliegue automático:"
    echo "   git add . && git commit -m 'Configuración SSH' && git push origin main"
    echo ""
    echo -e "${BLUE}💡 Comandos útiles:${NC}"
    echo "  ssh hostinger-kuchiuyas                    # Conectar al servidor"
    echo "  scp archivo.txt hostinger-kuchiuyas:/ruta/ # Transferir archivos"
    echo "  git subtree pull --prefix=packages/kuchiuyasM kuchiuyasM main --squash"
    echo ""
}

# Función principal
main() {
    echo -e "${BLUE}🚀 Iniciando configuración SSH para Hostinger...${NC}"
    
    # Obtener configuración
    get_config
    
    # Generar clave SSH
    generate_ssh_key
    
    # Configurar SSH
    setup_ssh_config
    
    # Probar conexión
    if test_ssh_connection; then
        # Configurar Git en el servidor
        setup_git_on_server
        
        # Configurar GitHub Actions
        setup_github_actions
        
        # Crear archivo de configuración
        create_config_file
        
        # Mostrar instrucciones finales
        show_final_instructions
    else
        echo -e "${RED}❌ No se pudo establecer conexión SSH${NC}"
        echo "Completa la configuración SSH en Hostinger y ejecuta nuevamente"
        exit 1
    fi
}

# Ejecutar función principal
main "$@"
