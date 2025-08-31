#!/bin/bash

# Script de Fusión y Despliegue - Kuchiuyas
# Fusiona kuchiuyas + kuchiuyasM y configura despliegue automático

set -e

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}🚀 Fusión y Despliegue Automático - Kuchiuyas${NC}"
echo "=================================================="

# Verificar que estamos en un repositorio Git
if [ ! -d ".git" ]; then
    echo -e "${RED}❌ Error: No estás en un repositorio Git${NC}"
    echo "Ejecuta este script desde el directorio del repo kuchiuyas"
    exit 1
fi

# Función para fusionar repositorios
fusionar_repos() {
    echo -e "${YELLOW}🔗 Fusionando repositorios...${NC}"
    
    # Verificar si ya existe el remote kuchiuyasM
    if git remote | grep -q "kuchiuyasM"; then
        echo -e "${YELLOW}⚠️  El remote kuchiuyasM ya existe${NC}"
        read -p "¿Quieres actualizar el subtree existente? (y/N): " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            echo "Operación cancelada"
            return 1
        fi
    else
        echo -e "${GREEN}✅ Agregando remote kuchiuyasM...${NC}"
        git remote add kuchiuyasM git@github.com:panacea-icono/kuchiuyasM.git
    fi
    
    echo -e "${GREEN}📥 Descargando cambios desde kuchiuyasM...${NC}"
    git fetch kuchiuyasM
    
    # Verificar si ya existe el subtree
    if [ -d "packages/kuchiuyasM" ]; then
        echo -e "${YELLOW}🔄 Actualizando subtree existente...${NC}"
        git subtree pull --prefix=packages/kuchiuyasM kuchiuyasM main --squash
    else
        echo -e "${GREEN}🔗 Creando subtree desde kuchiuyasM...${NC}"
        git subtree add --prefix=packages/kuchiuyasM kuchiuyasM main --squash
    fi
    
    echo -e "${GREEN}✅ Subtree creado/actualizado exitosamente${NC}"
    
    # Verificar el estado
    echo -e "${YELLOW}📊 Estado actual del repositorio:${NC}"
    git status --short
    
    echo -e "${YELLOW}📁 Estructura del directorio packages:${NC}"
    ls -la packages/
    
    return 0
}

# Función para configurar despliegue automático
configurar_despliegue() {
    echo -e "${YELLOW}🔄 Configurando despliegue automático...${NC}"
    
    # Crear directorio para workflows si no existe
    mkdir -p .github/workflows
    
    # Crear workflow de despliegue
    cat > .github/workflows/deploy-hostinger.yml << 'EOF'
name: Deploy to Hostinger WordPress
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
          token: ${{ secrets.GITHUB_TOKEN }}
      
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '18'
          cache: 'npm'
      
      - name: Install dependencies
        run: |
          if [ -f "package.json" ]; then
            npm ci
          fi
          if [ -f "web/package.json" ]; then
            cd web && npm ci && cd ..
          fi
      
      - name: Build project
        run: |
          if [ -f "web/package.json" ] && npm run --prefix web | grep -q "build"; then
            cd web && npm run build && cd ..
          fi
      
      - name: Deploy to Hostinger
        uses: appleboy/ssh-action@v1.0.3
        with:
          host: ${{ secrets.HOSTINGER_HOST }}
          username: ${{ secrets.HOSTINGER_USER }}
          key: ${{ secrets.HOSTINGER_SSH_KEY }}
          port: ${{ secrets.HOSTINGER_PORT }}
          script: |
            # Navegar al directorio del tema
            cd ${{ secrets.WEB_ROOT }}
            
            # Respaldar antes del despliegue
            if [ -d ".git" ]; then
              echo "Respaldando antes del despliegue..."
              cp -r . ../kuchiuyas-backup-$(date +%Y%m%d-%H%M%S)
            fi
            
            # Actualizar código desde GitHub
            echo "Actualizando código desde GitHub..."
            git fetch --all
            git reset --hard origin/main
            
            # Actualizar submódulos si existen
            if [ -f ".gitmodules" ]; then
              echo "Actualizando submódulos..."
              git submodule sync --recursive
              git submodule update --init --recursive
            fi
            
            # Aplicar permisos correctos para WordPress
            echo "Aplicando permisos..."
            find . -type d -exec chmod 755 {} \;
            find . -type f -exec chmod 644 {} \;
            
            # Limpiar archivos innecesarios en producción
            echo "Limpiando archivos de desarrollo..."
            rm -rf .git .github node_modules vendor composer.lock package-lock.json
            
            # Verificar despliegue
            echo "Despliegue completado en: $(pwd)"
            ls -la
            
            # Log del despliegue
            echo "Despliegue completado: $(date)" >> /tmp/kuchiuyas-deploy.log
      
      - name: Notify deployment status
        if: always()
        run: |
          if [ "${{ job.status }}" == "success" ]; then
            echo "✅ Despliegue exitoso en Hostinger"
          else
            echo "❌ Error en el despliegue"
          fi
EOF
    
    echo -e "${GREEN}✅ Workflow de despliegue creado${NC}"
}

# Función para crear archivo de configuración de despliegue
crear_config_despliegue() {
    echo -e "${YELLOW}📝 Creando configuración de despliegue...${NC}"
    
    # Crear archivo de configuración
    cat > config/deploy.config << 'EOF'
# Configuración de Despliegue - Kuchiuyas
# Este archivo contiene la configuración para el despliegue automático

# Repositorios
REPO_MAIN="panacea-icono/kuchiuyas"
REPO_SECONDARY="panacea-icono/kuchiuyasM"
BRANCH_MAIN="main"

# Configuración de Hostinger
HOSTINGER_HOST="TU_HOST_AQUI"
HOSTINGER_USER="TU_USUARIO_AQUI"
HOSTINGER_PORT="65002"
WEB_ROOT="~/domains/kuchiuyas.com/public_html/wp-content/themes/kuchiuyas-theme"

# Configuración de WordPress
WP_CONTENT_DIR="wordpress/"
WP_THEME_DIR="wordpress/themes/"
WP_PLUGIN_DIR="wordpress/plugins/"

# Configuración de respaldos
BACKUP_RETENTION_DAYS=7
BACKUP_DIR="~/domains/kuchiuyas.com/backups"

# Comandos útiles
SSH_CONNECT="ssh hostinger-kuchiuyas"
GIT_CLONE="git clone git@github.com:panacea-icono/kuchiuyas.git"
GIT_UPDATE="git fetch --all && git reset --hard origin/main"
EOF
    
    echo -e "${GREEN}✅ Archivo de configuración creado: config/deploy.config${NC}"
}

# Función para mostrar instrucciones de configuración
mostrar_instrucciones() {
    echo ""
    echo -e "${GREEN}🎉 Fusión y configuración completada!${NC}"
    echo "============================================="
    echo ""
    echo -e "${YELLOW}📋 Próximos pasos:${NC}"
    echo "1. Configurar secretos en GitHub Actions:"
    echo "   - Ve a tu repositorio > Settings > Secrets and variables > Actions"
    echo "   - Agrega los siguientes secretos:"
    echo ""
    echo "   HOSTINGER_HOST: tu-servidor.hostinger.com"
    echo "   HOSTINGER_USER: tu-usuario-ssh"
    echo "   HOSTINGER_PORT: 65002"
    echo "   HOSTINGER_SSH_KEY: contenido-de-tu-clave-privada"
    echo "   WEB_ROOT: ~/domains/kuchiuyas.com/public_html/wp-content/themes/kuchiuyas-theme"
    echo ""
    echo "2. Hacer commit y push:"
    echo "   git add ."
    echo "   git commit -m 'Fusión de repositorios y configuración de despliegue'"
    echo "   git push origin main"
    echo ""
    echo "3. Verificar que se ejecute el workflow en GitHub Actions"
    echo ""
    echo -e "${BLUE}💡 Comandos útiles:${NC}"
    echo "  git subtree pull --prefix=packages/kuchiuyasM kuchiuyasM main --squash"
    echo "  ssh hostinger-kuchiuyas"
    echo "  docker-compose up -d"
    echo ""
}

# Función principal
main() {
    echo -e "${BLUE}🚀 Iniciando fusión y configuración de despliegue...${NC}"
    
    # Fusionar repositorios
    if fusionar_repos; then
        # Configurar despliegue automático
        configurar_despliegue
        
        # Crear archivo de configuración
        crear_config_despliegue
        
        # Mostrar instrucciones
        mostrar_instrucciones
        
        echo -e "${GREEN}✅ Proceso completado exitosamente!${NC}"
    else
        echo -e "${RED}❌ Error en la fusión de repositorios${NC}"
        exit 1
    fi
}

# Ejecutar función principal
main "$@"
