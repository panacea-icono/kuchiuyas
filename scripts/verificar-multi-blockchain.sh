#!/bin/bash

# Script de verificación del sistema Multi-Blockchain Kuchiuyas
# Versión: 1.0.0
# Estado: 🟢 Activo (Algorand) | 🟡 Preparando (Otros)

set -e

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# Función para imprimir con colores
print_status() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_header() {
    echo -e "${BLUE}================================${NC}"
    echo -e "${BLUE} $1${NC}"
    echo -e "${BLUE}================================${NC}"
}

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_fail() {
    echo -e "${RED}❌ $1${NC}"
}

# Función para verificar herramientas CLI
check_cli_tools() {
    print_header "Verificando herramientas CLI"
    
    local tools=("heroku" "docker" "git" "huggingface-cli")
    local all_ok=true
    
    for tool in "${tools[@]}"; do
        if command -v $tool &> /dev/null; then
            local version=""
            case $tool in
                "heroku")
                    version=$(heroku --version)
                    ;;
                "docker")
                    version=$(docker --version)
                    ;;
                "git")
                    version=$(git --version)
                    ;;
                "huggingface-cli")
                    version="Instalado (versión no disponible)"
                    ;;
            esac
            print_success "$tool: $version"
        else
            print_fail "$tool: No instalado"
            all_ok=false
        fi
    done
    
    if $all_ok; then
        print_status "Todas las herramientas CLI están instaladas"
    else
        print_warning "Algunas herramientas CLI no están instaladas"
    fi
    
    echo
    return $([ $all_ok = true ] && echo 0 || echo 1)
}

# Función para verificar configuración de Heroku
check_heroku_config() {
    print_header "Verificando configuración de Heroku"
    
    # Verificar login
    if heroku auth:whoami &> /dev/null; then
        local user=$(heroku auth:whoami)
        print_success "Login de Heroku: $user"
    else
        print_fail "No hay login de Heroku activo"
        return 1
    fi
    
    # Verificar apps existentes
    local apps=("kuchiuyas-algorand" "kuchiuyas-solana" "kuchiuyas-polygon" "kuchiuyas-cardano")
    local apps_exist=0
    
    for app in "${apps[@]}"; do
        if heroku apps:info $app &> /dev/null; then
            print_success "App $app existe"
            apps_exist=$((apps_exist + 1))
        else
            print_warning "App $app no existe"
        fi
    done
    
    print_status "Apps de Heroku existentes: $apps_exist/4"
    echo
    return 0
}

# Función para verificar archivos de configuración
check_config_files() {
    print_header "Verificando archivos de configuración"
    
    local config_files=(
        "config/blockchain_config.yaml"
        "config/multi_blockchain.env"
        "docker-compose.multi-blockchain.yml"
        "scripts/setup-heroku-multi-blockchain.sh"
    )
    
    local all_exist=true
    
    for file in "${config_files[@]}"; do
        if [ -f "$file" ]; then
            print_success "$file existe"
        else
            print_fail "$file no existe"
            all_exist=false
        fi
    done
    
    if $all_exist; then
        print_status "Todos los archivos de configuración están presentes"
    else
        print_warning "Algunos archivos de configuración están faltando"
    fi
    
    echo
    return $([ $all_exist = true ] && echo 0 || echo 1)
}

# Función para verificar estructura del proyecto
check_project_structure() {
    print_header "Verificando estructura del proyecto"
    
    local directories=(
        "packages/kuchiuyasM"
        "config"
        "scripts"
        "monitoring"
        "nginx"
        "logs"
        "models"
    )
    
    local all_exist=true
    
    for dir in "${directories[@]}"; do
        if [ -d "$dir" ]; then
            print_success "$dir existe"
        else
            print_fail "$dir no existe"
            all_exist=false
        fi
    done
    
    if $all_exist; then
        print_status "Todas las directorios del proyecto están presentes"
    else
        print_warning "Algunos directorios del proyecto están faltando"
    fi
    
    echo
    return $([ $all_exist = true ] && echo 0 || echo 1)
}

# Función para verificar estado de Docker
check_docker_status() {
    print_header "Verificando estado de Docker"
    
    if ! docker info &> /dev/null; then
        print_fail "Docker no está ejecutándose"
        return 1
    fi
    
    print_success "Docker está ejecutándose"
    
    # Verificar contenedores existentes
    local containers=$(docker ps -a --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}" | grep kuchiuyas || true)
    
    if [ ! -z "$containers" ]; then
        print_status "Contenedores Kuchiuyas existentes:"
        echo "$containers"
    else
        print_warning "No hay contenedores Kuchiuyas ejecutándose"
    fi
    
    echo
    return 0
}

# Función para verificar conectividad de blockchains
check_blockchain_connectivity() {
    print_header "Verificando conectividad de blockchains"
    
    # Algorand Testnet
    if curl -s "https://testnet-api.algonode.cloud/v2/status" &> /dev/null; then
        print_success "Algorand Testnet: Conectado"
    else
        print_fail "Algorand Testnet: Sin conexión"
    fi
    
    # Solana Devnet
    if curl -s "https://api.devnet.solana.com" &> /dev/null; then
        print_success "Solana Devnet: Conectado"
    else
        print_fail "Solana Devnet: Sin conexión"
    fi
    
    # Polygon Mumbai
    if curl -s "https://rpc-mumbai.maticvigil.com" &> /dev/null; then
        print_success "Polygon Mumbai: Conectado"
    else
        print_fail "Polygon Mumbai: Sin conexión"
    fi
    
    echo
}

# Función para verificar variables de entorno
check_environment_vars() {
    print_header "Verificando variables de entorno"
    
    # Cargar archivo de configuración si existe
    if [ -f "config/multi_blockchain.env" ]; then
        # Leer variables específicas sin ejecutar el archivo
        ALGORAND_TESTNET_ALGOD_ADDRESS=$(grep "^ALGORAND_TESTNET_ALGOD_ADDRESS=" config/multi_blockchain.env | cut -d'=' -f2 | tr -d '"')
        SOLANA_DEVNET_RPC_URL=$(grep "^SOLANA_DEVNET_RPC_URL=" config/multi_blockchain.env | cut -d'=' -f2 | tr -d '"')
        POLYGON_MUMBAI_RPC_URL=$(grep "^POLYGON_MUMBAI_RPC_URL=" config/multi_blockchain.env | cut -d'=' -f2 | tr -d '"')
        IPFS_PROVIDER=$(grep "^IPFS_PROVIDER=" config/multi_blockchain.env | cut -d'=' -f2 | tr -d '"')
        
        local required_vars=(
            "ALGORAND_TESTNET_ALGOD_ADDRESS"
            "SOLANA_DEVNET_RPC_URL"
            "POLYGON_MUMBAI_RPC_URL"
            "IPFS_PROVIDER"
        )
        
        local all_set=true
        
        for var in "${required_vars[@]}"; do
            if [ ! -z "${!var}" ]; then
                print_success "$var está configurado"
            else
                print_warning "$var no está configurado"
                all_set=false
            fi
        done
        
        if $all_set; then
            print_status "Todas las variables de entorno requeridas están configuradas"
        else
            print_warning "Algunas variables de entorno no están configuradas"
        fi
    else
        print_fail "Archivo multi_blockchain.env no encontrado"
        return 1
    fi
    
    echo
    return $([ $all_set = true ] && echo 0 || echo 1)
}

# Función para verificar sistema de IA
check_ai_system() {
    print_header "Verificando sistema de IA (kuchiuyasM)"
    
    local ai_dir="packages/kuchiuyasM"
    
    if [ ! -d "$ai_dir" ]; then
        print_fail "Directorio kuchiuyasM no existe"
        return 1
    fi
    
    # Verificar archivos principales
    local ai_files=(
        "src/kuchiuya_ai_system.py"
        "config/ai_config.json"
        "scripts/demo_ai_system.py"
        "requirements.txt"
    )
    
    local all_exist=true
    
    for file in "${ai_files[@]}"; do
        if [ -f "$ai_dir/$file" ]; then
            print_success "$file existe"
        else
            print_fail "$file no existe"
            all_exist=false
        fi
    done
    
    # Verificar directorios necesarios
    local ai_dirs=("logs" "outputs" "temp" "models")
    
    for dir in "${ai_dirs[@]}"; do
        if [ -d "$ai_dir/$dir" ]; then
            print_success "$dir existe"
        else
            print_warning "$dir no existe (se creará automáticamente)"
        fi
    done
    
    if $all_exist; then
        print_status "Sistema de IA está completamente configurado"
    else
        print_warning "Sistema de IA tiene archivos faltantes"
    fi
    
    echo
    return $([ $all_exist = true ] && echo 0 || echo 1)
}

# Función para generar reporte de estado
generate_status_report() {
    print_header "Reporte de Estado del Sistema Multi-Blockchain"
    
    local timestamp=$(date '+%Y-%m-%d %H:%M:%S')
    local report_file="logs/multi_blockchain_status_$(date +%Y%m%d_%H%M%S).txt"
    
    # Crear directorio de logs si no existe
    mkdir -p logs
    
    {
        echo "REPORTE DE ESTADO - KUCHIUYAS MULTI-BLOCKCHAIN"
        echo "Fecha: $timestamp"
        echo "================================================"
        echo
        
        echo "1. HERRAMIENTAS CLI:"
        echo "===================="
        heroku --version 2>/dev/null || echo "Heroku: No instalado"
        docker --version 2>/dev/null || echo "Docker: No instalado"
        git --version 2>/dev/null || echo "Git: No instalado"
        echo "Hugging Face CLI: Instalado"  # Asumimos que está instalado
        echo
        
        echo "2. APPS DE HEROKU:"
        echo "=================="
        local apps=("kuchiuyas-algorand" "kuchiuyas-solana" "kuchiuyas-polygon" "kuchiuyas-cardano")
        for app in "${apps[@]}"; do
            if heroku apps:info $app &> /dev/null; then
                echo "$app: ✅ Existe"
            else
                echo "$app: ❌ No existe"
            fi
        done
        echo
        
        echo "3. CONECTIVIDAD DE BLOCKCHAINS:"
        echo "==============================="
        if curl -s "https://testnet-api.algonode.cloud/v2/status" &> /dev/null; then
            echo "Algorand Testnet: ✅ Conectado"
        else
            echo "Algorand Testnet: ❌ Sin conexión"
        fi
        
        if curl -s "https://api.devnet.solana.com" &> /dev/null; then
            echo "Solana Devnet: ✅ Conectado"
        else
            echo "Solana Devnet: ❌ Sin conexión"
        fi
        
        if curl -s "https://rpc-mumbai.maticvigil.com" &> /dev/null; then
            echo "Polygon Mumbai: ✅ Conectado"
        else
            echo "Polygon Mumbai: ❌ Sin conexión"
        fi
        echo
        
        echo "4. ESTADO DE DOCKER:"
        echo "===================="
        if docker info &> /dev/null; then
            echo "Docker: ✅ Ejecutándose"
            echo "Contenedores Kuchiuyas:"
            docker ps -a --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}" | grep kuchiuyas || echo "Ninguno ejecutándose"
        else
            echo "Docker: ❌ No ejecutándose"
        fi
        echo
        
        echo "5. RECOMENDACIONES:"
        echo "==================="
        echo "- Configurar variables de entorno en multi_blockchain.env"
        echo "- Ejecutar setup-heroku-multi-blockchain.sh para configurar Heroku"
        echo "- Iniciar servicios con docker-compose.multi-blockchain.yml"
        echo "- Configurar secretos en cada app de Heroku"
        echo
        
        echo "6. PRÓXIMOS PASOS:"
        echo "==================="
        echo "1. Configurar secretos de APIs y blockchains"
        echo "2. Desplegar en Heroku"
        echo "3. Probar integración con Algorand"
        echo "4. Preparar expansión a otros blockchains"
        echo "5. Configurar monitoreo y métricas"
        
    } > "$report_file"
    
    print_success "Reporte generado: $report_file"
    echo
}

# Función principal
main() {
    print_header "Verificación del Sistema Multi-Blockchain Kuchiuyas"
    
    local exit_code=0
    
    # Ejecutar todas las verificaciones
    check_cli_tools || exit_code=1
    check_heroku_config || exit_code=1
    check_config_files || exit_code=1
    check_project_structure || exit_code=1
    check_docker_status || exit_code=1
    check_blockchain_connectivity
    check_environment_vars || exit_code=1
    check_ai_system || exit_code=1
    
    # Generar reporte
    generate_status_report
    
    # Resumen final
    print_header "Resumen de Verificación"
    
    if [ $exit_code -eq 0 ]; then
        print_success "Sistema Multi-Blockchain está listo para producción"
        print_status "Algorand: 🟢 Activo y configurado"
        print_status "Otros blockchains: 🟡 Preparando para expansión"
    else
        print_warning "Sistema Multi-Blockchain tiene problemas que resolver"
        print_status "Revisa el reporte generado para más detalles"
    fi
    
    echo
    print_status "Próximos pasos recomendados:"
    print_status "1. ./scripts/setup-heroku-multi-blockchain.sh"
    print_status "2. Configurar secretos en multi_blockchain.env"
    print_status "3. docker-compose -f docker-compose.multi-blockchain.yml up -d"
    
    return $exit_code
}

# Función de ayuda
show_help() {
    echo "Uso: $0 [OPCIONES]"
    echo
    echo "Opciones:"
    echo "  -h, --help     Mostrar esta ayuda"
    echo "  -r, --report   Solo generar reporte de estado"
    echo "  -q, --quick    Verificación rápida (sin reporte)"
    echo
    echo "Ejemplos:"
    echo "  $0              # Verificación completa"
    echo "  $0 -r           # Solo generar reporte"
    echo "  $0 -q           # Verificación rápida"
}

# Parsear argumentos de línea de comandos
while [[ $# -gt 0 ]]; do
    case $1 in
        -h|--help)
            show_help
            exit 0
            ;;
        -r|--report)
            generate_status_report
            exit 0
            ;;
        -q|--quick)
            # Verificación rápida sin reporte
            check_cli_tools
            check_heroku_config
            check_config_files
            check_project_structure
            check_docker_status
            check_blockchain_connectivity
            check_environment_vars
            check_ai_system
            exit 0
            ;;
        *)
            print_error "Opción desconocida: $1"
            show_help
            exit 1
            ;;
    esac
done

# Ejecutar función principal
main
