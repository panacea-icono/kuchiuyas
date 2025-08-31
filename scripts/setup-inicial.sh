#!/bin/bash

# Script de Configuración Inicial - Kuchiuyas Integrado
# Integra kuchiuya_Flow + kuchiuyas_ai + WordPress existente

set -e

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}🚀 Configuración Inicial de Kuchiuyas Integrado${NC}"
echo "=================================================="

# Verificar que estamos en el directorio correcto
if [ ! -d ".git" ]; then
    echo -e "${RED}❌ Error: No estás en un repositorio Git${NC}"
    echo "Ejecuta este script desde el directorio del repo kuchiuyas"
    exit 1
fi

# Crear estructura de directorios
echo -e "${YELLOW}📁 Creando estructura de directorios...${NC}"

mkdir -p src/{api,services,hooks,config,utils,training,data,models}
mkdir -p web/{pages,styles,components,public}
mkdir -p ai/{models,training,data,memoria_contextual}
mkdir -p wordpress/{themes,plugins,uploads}
mkdir -p docs/{api,deployment,ai,wordpress}
mkdir -p scripts/{deploy,ai,wordpress}
mkdir -p config/{env,ai,wordpress}

echo -e "${GREEN}✅ Estructura de directorios creada${NC}"

# Copiar archivos de kuchiuya_Flow
echo -e "${YELLOW}📋 Copiando archivos de kuchiuya_Flow...${NC}"

if [ -d "/Users/kuchimac/kuchiuya_Flow" ]; then
    # Copiar archivos principales
    cp -r "/Users/kuchimac/kuchiuya_Flow/src/"* src/ 2>/dev/null || echo "⚠️  Algunos archivos no se pudieron copiar"
    cp -r "/Users/kuchimac/kuchiuya_Flow/web_adictiva_kuchiuyas/"* web/ 2>/dev/null || echo "⚠️  Algunos archivos no se pudieron copiar"
    cp -r "/Users/kuchimac/kuchiuya_Flow/docs/"* docs/ 2>/dev/null || echo "⚠️  Algunos archivos no se pudieron copiar"
    cp -r "/Users/kuchimac/kuchiuya_Flow/scripts/"* scripts/ 2>/dev/null || echo "⚠️  Algunos archivos no se pudieron copiar"
    cp -r "/Users/kuchimac/kuchiuya_Flow/config/"* config/ 2>/dev/null || echo "⚠️  Algunos archivos no se pudieron copiar"
    
    # Copiar archivos de configuración importantes
    cp "/Users/kuchimac/kuchiuya_Flow/requirements.txt" requirements.txt 2>/dev/null || echo "⚠️  requirements.txt no encontrado"
    cp "/Users/kuchimac/kuchiuya_Flow/config.env" config/env/kuchiuya_flow.env 2>/dev/null || echo "⚠️  config.env no encontrado"
    
    echo -e "${GREEN}✅ Archivos de kuchiuya_Flow copiados${NC}"
else
    echo -e "${RED}❌ Directorio kuchiuya_Flow no encontrado${NC}"
fi

# Copiar archivos de kuchiuyas_ai
echo -e "${YELLOW}📋 Copiando archivos de kuchiuyas_ai...${NC}"

if [ -d "/Users/kuchimac/kuchiuyas_ai" ]; then
    cp -r "/Users/kuchimac/kuchiuyas_ai/"* ai/ 2>/dev/null || echo "⚠️  Algunos archivos no se pudieron copiar"
    echo -e "${GREEN}✅ Archivos de kuchiuyas_ai copiados${NC}"
else
    echo -e "${RED}❌ Directorio kuchiuyas_ai no encontrado${NC}"
fi

# Copiar archivos de WordPress existente
echo -e "${YELLOW}📋 Copiando archivos de WordPress...${NC}"

if [ -d "/Users/kuchimac/Downloads/kuchiuyas/public_html" ]; then
    # Copiar solo el contenido de WordPress (no el core)
    cp -r "/Users/kuchimac/Downloads/kuchiuyas/public_html/wp-content/"* wordpress/ 2>/dev/null || echo "⚠️  Algunos archivos no se pudieron copiar"
    cp "/Users/kuchimac/Downloads/kuchiuyas/public_html/.htaccess" wordpress/.htaccess 2>/dev/null || echo "⚠️  .htaccess no encontrado"
    
    echo -e "${GREEN}✅ Archivos de WordPress copiados${NC}"
else
    echo -e "${RED}❌ Directorio WordPress no encontrado${NC}"
fi

# Crear archivo de configuración integrado
echo -e "${YELLOW}⚙️  Creando configuración integrada...${NC}"

cat > config/integration.env << 'EOF'
# Configuración Integrada - Kuchiuyas
# Combina kuchiuya_Flow + kuchiuyas_ai + WordPress

# Configuración del Proyecto
PROJECT_NAME=Kuchiuyas
PROJECT_VERSION=1.0.0
PROJECT_ENV=development

# Configuración de AI
AI_MODEL_PATH=ai/models/
AI_TRAINING_DATA=ai/training/
AI_MEMORY_PATH=ai/memoria_contextual/

# Configuración de Web
WEB_PORT=3000
WEB_HOST=localhost
WEB_BUILD_DIR=web/.next

# Configuración de WordPress
WP_CONTENT_DIR=wordpress/
WP_THEME_DIR=wordpress/themes/
WP_PLUGIN_DIR=wordpress/plugins/

# Configuración de Despliegue
DEPLOY_TARGET=hostinger
DEPLOY_METHOD=github_actions
DEPLOY_BRANCH=main

# Configuración de Base de Datos
DB_HOST=localhost
DB_NAME=kuchiuyas
DB_USER=kuchiuyas_user
DB_PASS=secure_password_here

# Configuración de API
API_PORT=8000
API_HOST=localhost
API_VERSION=v1

# Configuración de Seguridad
SECRET_KEY=your_secret_key_here
JWT_SECRET=your_jwt_secret_here
ENCRYPTION_KEY=your_encryption_key_here
EOF

echo -e "${GREEN}✅ Archivo de configuración integrada creado${NC}"

# Crear requirements.txt integrado
echo -e "${YELLOW}📦 Creando requirements.txt integrado...${NC}"

cat > requirements.txt << 'EOF'
# Requirements Integrados - Kuchiuyas
# Combina dependencias de kuchiuya_Flow + kuchiuyas_ai

# Core dependencies
fastapi==0.104.1
uvicorn==0.24.0
python-dotenv==1.0.0
pydantic==2.5.0

# AI/ML dependencies
torch==2.1.1
transformers==4.36.0
numpy==1.24.3
pandas==2.1.3
scikit-learn==1.3.2

# Web dependencies
requests==2.31.0
aiohttp==3.9.1
beautifulsoup4==4.12.2

# Database dependencies
sqlalchemy==2.0.23
alembic==1.12.1
psycopg2-binary==2.9.9

# Security dependencies
cryptography==41.0.7
passlib==1.7.4
python-jose==3.3.0

# Development dependencies
pytest==7.4.3
black==23.11.0
flake8==6.1.0
mypy==1.7.1

# WordPress integration
python-wordpress-xmlrpc==2.3
wordpress-xmlrpc==2.3

# Algorand integration
py-algorand-sdk==2.0.0
algosdk==2.0.0
EOF
