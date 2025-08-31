#!/bin/bash

# Script para despliegue manual en Hostinger
# Uso: ./scripts/deploy-manual.sh [HOST] [USER] [PORT] [WEB_ROOT]

set -e

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}🚀 Script de Despliegue Manual en Hostinger${NC}"
echo "================================================"

# Verificar argumentos
if [ $# -lt 4 ]; then
    echo -e "${RED}❌ Uso: $0 <HOST> <USER> <PORT> <WEB_ROOT>${NC}"
    echo ""
    echo "Ejemplo:"
    echo "  $0 123.456.789.012 usuario 65002 ~/domains/tu-dominio.com/public_html/wp-content/themes/kuchiuyas-theme"
    echo ""
    echo "Variables de entorno alternativas:"
    echo "  HOSTINGER_HOST=123.456.789.012"
    echo "  HOSTINGER_USER=usuario"
    echo "  HOSTINGER_PORT=65002"
    echo "  HOSTINGER_WEB_ROOT=~/domains/tu-dominio.com/public_html/wp-content/themes/kuchiuyas-theme"
    echo ""
    exit 1
fi

# Configuración desde argumentos o variables de entorno
HOST=${1:-$HOSTINGER_HOST}
USER=${2:-$HOSTINGER_USER}
PORT=${3:-$HOSTINGER_PORT}
WEB_ROOT=${4:-$HOSTINGER_WEB_ROOT}

echo -e "${YELLOW}📋 Configuración de despliegue:${NC}"
echo "  Host: $HOST"
echo "  Usuario: $USER"
echo "  Puerto: $PORT"
echo "  Web Root: $WEB_ROOT"
echo ""

# Verificar que SSH esté disponible
if ! command -v ssh &> /dev/null; then
    echo -e "${RED}❌ Error: SSH no está instalado${NC}"
    exit 1
fi

# Verificar conectividad SSH
echo -e "${YELLOW}🔍 Verificando conectividad SSH...${NC}"
if ! ssh -p $PORT -o ConnectTimeout=10 -o BatchMode=yes $USER@$HOST "echo 'Conexión SSH exitosa'" 2>/dev/null; then
    echo -e "${RED}❌ Error: No se puede conectar por SSH${NC}"
    echo "Verifica:"
    echo "  - Host, usuario y puerto correctos"
    echo "  - Clave SSH configurada"
    echo "  - Firewall del servidor"
    exit 1
fi

echo -e "${GREEN}✅ Conexión SSH establecida${NC}"

# Ejecutar despliegue
echo -e "${YELLOW}🚀 Iniciando despliegue...${NC}"

ssh -p $PORT $USER@$HOST << 'EOF'
set -e

echo "📁 Navegando al directorio del tema..."
cd $WEB_ROOT

if [ ! -d ".git" ]; then
    echo "❌ Error: No se encontró repositorio Git en $WEB_ROOT"
    exit 1
fi

echo "💾 Respaldando antes del despliegue..."
BACKUP_DIR="../kuchiuyas-backup-$(date +%Y%m%d-%H%M%S)"
cp -r . "$BACKUP_DIR"
echo "✅ Respaldo creado en: $BACKUP_DIR"

echo "📥 Actualizando código desde GitHub..."
git fetch --all
git reset --hard origin/main

echo "🔄 Verificando submódulos..."
if [ -f ".gitmodules" ]; then
    echo "📦 Actualizando submódulos..."
    git submodule sync --recursive
    git submodule update --init --recursive
fi

echo "🔒 Aplicando permisos correctos..."
find . -type d -exec chmod 755 {} \;
find . -type f -exec chmod 644 {} \;

echo "🧹 Limpiando archivos de desarrollo..."
rm -rf .git .github node_modules vendor composer.lock package-lock.json

echo "✅ Despliegue completado exitosamente!"
echo "📊 Contenido del directorio:"
ls -la

echo "📝 Registrando despliegue..."
echo "Despliegue manual completado: $(date) - Usuario: $USER" >> /tmp/kuchiuyas-deploy.log
EOF

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Despliegue completado exitosamente!${NC}"
    echo -e "${BLUE}🌐 Tu sitio WordPress ha sido actualizado${NC}"
else
    echo -e "${RED}❌ Error durante el despliegue${NC}"
    exit 1
fi

echo ""
echo -e "${YELLOW}💡 Próximos pasos:${NC}"
echo "1. Verifica tu sitio web"
echo "2. Revisa los logs de WordPress si hay errores"
echo "3. Para futuros despliegues, usa: git push origin main"
echo ""
echo -e "${GREEN}🎉 ¡Despliegue completado!${NC}"

