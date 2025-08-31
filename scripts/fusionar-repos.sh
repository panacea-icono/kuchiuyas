#!/bin/bash

# Script para fusionar repositorios kuchiuyas y kuchiuyasM
# Uso: ./scripts/fusionar-repos.sh

set -e

echo "🚀 Iniciando fusión de repositorios Kuchiuyas..."

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Verificar que estamos en el directorio correcto
if [ ! -d ".git" ]; then
    echo -e "${RED}❌ Error: No estás en un repositorio Git${NC}"
    echo "Ejecuta este script desde el directorio del repo kuchiuyas"
    exit 1
fi

# Verificar que git está disponible
if ! command -v git &> /dev/null; then
    echo -e "${RED}❌ Error: Git no está instalado${NC}"
    exit 1
fi

echo -e "${YELLOW}📋 Verificando estado actual del repositorio...${NC}"

# Verificar si ya existe el remote kuchiuyasM
if git remote | grep -q "kuchiuyasM"; then
    echo -e "${YELLOW}⚠️  El remote kuchiuyasM ya existe${NC}"
    read -p "¿Quieres continuar y actualizar? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Operación cancelada"
        exit 0
    fi
else
    echo -e "${GREEN}✅ Agregando remote kuchiuyasM...${NC}"
    git remote add kuchiuyasM git@github.com:panacea-icono/kuchiuyasM.git
fi

echo -e "${GREEN}📥 Descargando cambios desde kuchiuyasM...${NC}"
git fetch kuchiuyasM

# Verificar si ya existe el subtree
if [ -d "packages/kuchiuyasM" ]; then
    echo -e "${YELLOW}⚠️  El directorio packages/kuchiuyasM ya existe${NC}"
    read -p "¿Quieres actualizar el subtree existente? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo -e "${GREEN}🔄 Actualizando subtree existente...${NC}"
        git subtree pull --prefix=packages/kuchiuyasM kuchiuyasM main --squash
    else
        echo "Operación cancelada"
        exit 0
    fi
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

echo -e "${GREEN}🎯 Subtree configurado en packages/kuchiuyasM${NC}"
echo -e "${YELLOW}💡 Para futuras actualizaciones, ejecuta:${NC}"
echo "git subtree pull --prefix=packages/kuchiuyasM kuchiuyasM main --squash"

echo -e "${GREEN}✅ Fusión completada exitosamente!${NC}"
echo -e "${YELLOW}📤 No olvides hacer push: git push origin main${NC}"

