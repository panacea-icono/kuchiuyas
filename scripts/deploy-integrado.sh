#!/bin/bash

# Script de Despliegue Integrado - Kuchiuyas
# Despliega el sistema completo: AI + Web + WordPress + Despliegue Automático

set -e

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
NC='\033[0m' # No Color

echo -e "${PURPLE}🚀 Despliegue Integrado de Kuchiuyas${NC}"
echo "=============================================="

# Función para mostrar ayuda
show_help() {
    echo "Uso: $0 [OPCIÓN]"
    echo ""
    echo "Opciones:"
    echo "  -h, --help          Mostrar esta ayuda"
    echo "  -d, --docker        Desplegar con Docker Compose"
    echo "  -w, --wordpress     Desplegar solo WordPress"
    echo "  -a, --ai            Desplegar solo servicios de AI"
    echo "  -f, --full          Despliegue completo (recomendado)"
    echo "  -c, --clean         Limpiar y reinstalar"
    echo ""
    echo "Ejemplos:"
    echo "  $0 --full           # Despliegue completo"
    echo "  $0 --docker         # Solo Docker"
    echo "  $0 --wordpress      # Solo WordPress"
}

# Función para verificar dependencias
check_dependencies() {
    echo -e "${YELLOW}🔍 Verificando dependencias...${NC}"
    
    local missing_deps=()
    
    # Verificar Docker
    if ! command -v docker &> /dev/null; then
        missing_deps+=("docker")
    fi
    
    # Verificar Docker Compose
    if ! command -v docker-compose &> /dev/null; then
        missing_deps+=("docker-compose")
    fi
    
    # Verificar Python
    if ! command -v python3 &> /dev/null; then
        missing_deps+=("python3")
    fi
    
    # Verificar Node.js
    if ! command -v node &> /dev/null; then
        missing_deps+=("node")
    fi
    
    # Verificar Git
    if ! command -v git &> /dev/null; then
        missing_deps+=("git")
    fi
    
    if [ ${#missing_deps[@]} -gt 0 ]; then
        echo -e "${RED}❌ Dependencias faltantes: ${missing_deps[*]}${NC}"
        echo "Instala las dependencias faltantes antes de continuar"
        exit 1
    fi
    
    echo -e "${GREEN}✅ Todas las dependencias están instaladas${NC}"
}

# Función para preparar el entorno
prepare_environment() {
    echo -e "${YELLOW}⚙️  Preparando entorno...${NC}"
    
    # Crear directorios necesarios
    mkdir -p {logs,data,models,uploads,temp,backups,ssl,nginx/conf.d,monitoring}
    
    # Copiar archivos de configuración si no existen
    if [ ! -f "config/integration.env" ]; then
        cp "config/integration.env.example" "config/integration.env" 2>/dev/null || echo "⚠️  Archivo de configuración no encontrado"
    fi
    
    # Configurar permisos
    chmod +x scripts/*.sh
    chmod +x main.py
    
    echo -e "${GREEN}✅ Entorno preparado${NC}"
}

# Función para desplegar con Docker
deploy_docker() {
    echo -e "${YELLOW}🐳 Desplegando con Docker Compose...${NC}"
    
    # Construir imágenes
    echo "Construyendo imágenes Docker..."
    docker-compose build --no-cache
    
    # Iniciar servicios
    echo "Iniciando servicios..."
    docker-compose up -d
    
    # Verificar estado
    echo "Verificando estado de los servicios..."
    docker-compose ps
    
    echo -e "${GREEN}✅ Servicios Docker desplegados${NC}"
}

# Función para desplegar WordPress
deploy_wordpress() {
    echo -e "${YELLOW}🌐 Desplegando WordPress...${NC}"
    
    if [ -d "wordpress" ]; then
        echo "Configurando tema personalizado..."
        
        # Crear enlace simbólico al tema
        if [ ! -L "wordpress/themes/kuchiuyas-theme" ]; then
            ln -sf "$(pwd)/web-root/themes/kuchiuyas-theme" "wordpress/themes/"
        fi
        
        # Configurar permisos
        find wordpress -type d -exec chmod 755 {} \;
        find wordpress -type f -exec chmod 644 {} \;
        
        echo -e "${GREEN}✅ WordPress configurado${NC}"
    else
        echo -e "${RED}❌ Directorio WordPress no encontrado${NC}"
    fi
}

# Función para desplegar servicios de AI
deploy_ai() {
    echo -e "${YELLOW}🤖 Desplegando servicios de AI...${NC}"
    
    # Verificar modelos de AI
    if [ -d "ai/models" ]; then
        echo "Modelos de AI encontrados"
        ls -la ai/models/
    else
        echo "⚠️  No se encontraron modelos de AI"
    fi
    
    # Instalar dependencias de Python
    if [ -f "requirements.txt" ]; then
        echo "Instalando dependencias de Python..."
        pip3 install -r requirements.txt
    fi
    
    echo -e "${GREEN}✅ Servicios de AI desplegados${NC}"
}

# Función para desplegar web
deploy_web() {
    echo -e "${YELLOW}🌍 Desplegando aplicación web...${NC}"
    
    if [ -d "web" ] && [ -f "web/package.json" ]; then
        echo "Instalando dependencias de Node.js..."
        cd web && npm install && cd ..
        
        echo "Construyendo aplicación..."
        cd web && npm run build && cd ..
        
        echo -e "${GREEN}✅ Aplicación web desplegada${NC}"
    else
        echo -e "${RED}❌ Directorio web no encontrado${NC}"
    fi
}

# Función para desplegar todo
deploy_full() {
    echo -e "${BLUE}🚀 Iniciando despliegue completo...${NC}"
    
    check_dependencies
    prepare_environment
    deploy_ai
    deploy_web
    deploy_wordpress
    deploy_docker
    
    echo -e "${GREEN}🎉 Despliegue completo finalizado!${NC}"
    echo ""
    echo -e "${YELLOW}📋 Servicios disponibles:${NC}"
    echo "  🌐 Web: http://localhost:3000"
    echo "  🔌 API: http://localhost:8000"
    echo "  📝 WordPress: http://localhost:8080"
    echo "  📊 Monitoreo: http://localhost:9090"
    echo ""
    echo -e "${YELLOW}💡 Comandos útiles:${NC}"
    echo "  docker-compose logs -f    # Ver logs"
    echo "  docker-compose ps         # Estado de servicios"
    echo "  docker-compose down       # Detener servicios"
}

# Función para limpiar
clean_deployment() {
    echo -e "${YELLOW}🧹 Limpiando despliegue...${NC}"
    
    # Detener servicios Docker
    docker-compose down -v 2>/dev/null || true
    
    # Limpiar imágenes
    docker system prune -f
    
    # Limpiar directorios temporales
    rm -rf {logs,data,models,uploads,temp,backups}
    
    echo -e "${GREEN}✅ Despliegue limpiado${NC}"
}

# Función principal
main() {
    case "${1:-}" in
        -h|--help)
            show_help
            exit 0
            ;;
        -d|--docker)
            check_dependencies
            deploy_docker
            ;;
        -w|--wordpress)
            deploy_wordpress
            ;;
        -a|--ai)
            deploy_ai
            ;;
        -f|--full)
            deploy_full
            ;;
        -c|--clean)
            clean_deployment
            ;;
        "")
            echo -e "${RED}❌ No se especificó ninguna opción${NC}"
            show_help
            exit 1
            ;;
        *)
            echo -e "${RED}❌ Opción desconocida: $1${NC}"
            show_help
            exit 1
            ;;
    esac
}

# Ejecutar función principal
main "$@"
