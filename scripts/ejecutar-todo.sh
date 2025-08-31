#!/bin/bash

# Script Principal - Configuración Completa de Kuchiuyas
# Ejecuta todos los pasos necesarios para vincular repositorios con Hostinger

set -e

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
NC='\033[0m'

echo -e "${PURPLE}🚀 CONFIGURACIÓN COMPLETA - KUCHIUYAS + HOSTINGER${NC}"
echo "========================================================"
echo ""

# Función para mostrar menú
show_menu() {
    echo -e "${BLUE}Selecciona una opción:${NC}"
    echo ""
    echo "1. 🔐 Configurar SSH para Hostinger"
    echo "2. 🔗 Fusionar repositorios (kuchiuyas + kuchiuyasM)"
    echo "3. 🚀 Configurar despliegue automático"
    echo "4. 🎯 Ejecutar TODO (recomendado)"
    echo "5. 📋 Ver estado actual"
    echo "6. 🧹 Limpiar configuración"
    echo "7. ❌ Salir"
    echo ""
}

# Función para verificar estado actual
check_status() {
    echo -e "${YELLOW}📋 Verificando estado actual...${NC}"
    echo ""
    
    # Verificar SSH
    if [ -f ~/.ssh/hostinger_key ]; then
        echo -e "${GREEN}✅ Clave SSH generada${NC}"
    else
        echo -e "${RED}❌ Clave SSH no encontrada${NC}"
    fi
    
    # Verificar configuración SSH
    if grep -q "hostinger-kuchiuyas" ~/.ssh/config 2>/dev/null; then
        echo -e "${GREEN}✅ Configuración SSH creada${NC}"
    else
        echo -e "${RED}❌ Configuración SSH no encontrada${NC}"
    fi
    
    # Verificar repositorio Git
    if [ -d ".git" ]; then
        echo -e "${GREEN}✅ Repositorio Git inicializado${NC}"
        
        # Verificar remotes
        if git remote | grep -q "kuchiuyasM"; then
            echo -e "${GREEN}✅ Remote kuchiuyasM configurado${NC}"
        else
            echo -e "${RED}❌ Remote kuchiuyasM no configurado${NC}"
        fi
        
        # Verificar subtree
        if [ -d "packages/kuchiuyasM" ]; then
            echo -e "${GREEN}✅ Subtree kuchiuyasM creado${NC}"
        else
            echo -e "${RED}❌ Subtree kuchiuyasM no encontrado${NC}"
        fi
    else
        echo -e "${RED}❌ No es un repositorio Git${NC}"
    fi
    
    # Verificar GitHub Actions
    if [ -f ".github/workflows/deploy-hostinger.yml" ]; then
        echo -e "${GREEN}✅ Workflow de GitHub Actions creado${NC}"
    else
        echo -e "${RED}❌ Workflow de GitHub Actions no encontrado${NC}"
    fi
    
    # Verificar archivos de configuración
    if [ -f "config/hostinger.env" ]; then
        echo -e "${GREEN}✅ Configuración de Hostinger creada${NC}"
    else
        echo -e "${RED}❌ Configuración de Hostinger no encontrada${NC}"
    fi
    
    echo ""
}

# Función para limpiar configuración
clean_config() {
    echo -e "${YELLOW}🧹 Limpiando configuración...${NC}"
    
    read -p "¿Estás seguro de que quieres limpiar toda la configuración? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Operación cancelada"
        return
    fi
    
    # Remover configuración SSH
    if [ -f ~/.ssh/hostinger_key ]; then
        rm ~/.ssh/hostinger_key*
        echo -e "${GREEN}✅ Claves SSH removidas${NC}"
    fi
    
    # Limpiar configuración SSH
    if [ -f ~/.ssh/config ]; then
        sed -i.bak '/# Configuración para Hostinger - Kuchiuyas/,/^$/d' ~/.ssh/config
        echo -e "${GREEN}✅ Configuración SSH limpiada${NC}"
    fi
    
    # Remover archivos de configuración
    rm -f config/hostinger.env config/deploy.config
    echo -e "${GREEN}✅ Archivos de configuración removidos${NC}"
    
    # Remover workflow
    rm -f .github/workflows/deploy-hostinger.yml
    echo -e "${GREEN}✅ Workflow removido${NC}"
    
    echo -e "${GREEN}✅ Configuración limpiada completamente${NC}"
}

# Función para ejecutar todo
run_everything() {
    echo -e "${PURPLE}🚀 Ejecutando configuración completa...${NC}"
    echo ""
    
    # Paso 1: Configurar SSH
    echo -e "${BLUE}=== PASO 1: Configuración SSH ===${NC}"
    ./scripts/setup-ssh-hostinger.sh
    
    echo ""
    echo -e "${BLUE}=== PASO 2: Fusión de Repositorios ===${NC}"
    ./scripts/fusionar-y-desplegar.sh
    
    echo ""
    echo -e "${GREEN}🎉 Configuración completa finalizada!${NC}"
    echo ""
    echo -e "${YELLOW}📋 Resumen de lo que se configuró:${NC}"
    echo "✅ Clave SSH generada y configurada"
    echo "✅ Conexión SSH a Hostinger establecida"
    echo "✅ Repositorios fusionados (kuchiuyas + kuchiuyasM)"
    echo "✅ Despliegue automático configurado"
    echo "✅ GitHub Actions configurado"
    echo ""
    echo -e "${BLUE}💡 Próximos pasos:${NC}"
    echo "1. Agregar la clave pública a GitHub"
    echo "2. Configurar secretos en GitHub Actions"
    echo "3. Hacer push para probar el despliegue automático"
    echo ""
}

# Función principal
main() {
    while true; do
        show_menu
        read -p "Selecciona una opción (1-7): " choice
        
        case $choice in
            1)
                echo ""
                echo -e "${BLUE}🔐 Configurando SSH para Hostinger...${NC}"
                ./scripts/setup-ssh-hostinger.sh
                ;;
            2)
                echo ""
                echo -e "${BLUE}🔗 Fusionando repositorios...${NC}"
                ./scripts/fusionar-y-desplegar.sh
                ;;
            3)
                echo ""
                echo -e "${BLUE}🚀 Configurando despliegue automático...${NC}"
                ./scripts/fusionar-y-desplegar.sh
                ;;
            4)
                echo ""
                run_everything
                break
                ;;
            5)
                echo ""
                check_status
                ;;
            6)
                echo ""
                clean_config
                ;;
            7)
                echo ""
                echo -e "${GREEN}👋 ¡Hasta luego!${NC}"
                exit 0
                ;;
            *)
                echo ""
                echo -e "${RED}❌ Opción inválida. Selecciona 1-7${NC}"
                ;;
        esac
        
        echo ""
        read -p "Presiona Enter para continuar..."
        echo ""
    done
}

# Verificar que estamos en el directorio correcto
if [ ! -d ".git" ]; then
    echo -e "${RED}❌ Error: No estás en un repositorio Git${NC}"
    echo "Ejecuta este script desde el directorio del repo kuchiuyas"
    exit 1
fi

# Verificar que los scripts existen
if [ ! -f "scripts/setup-ssh-hostinger.sh" ] || [ ! -f "scripts/fusionar-y-desplegar.sh" ]; then
    echo -e "${RED}❌ Error: Scripts de configuración no encontrados${NC}"
    echo "Asegúrate de que todos los scripts estén en el directorio scripts/"
    exit 1
fi

# Ejecutar función principal
main "$@"
