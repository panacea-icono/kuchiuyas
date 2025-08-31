#!/bin/bash

# Script de configuración de Heroku para Kuchiuyas Multi-Blockchain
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

# Función para verificar si una herramienta está instalada
check_tool() {
    if command -v $1 &> /dev/null; then
        print_status "$1 está instalado"
        return 0
    else
        print_error "$1 no está instalado"
        return 1
    fi
}

# Función para verificar login de Heroku
check_heroku_login() {
    if heroku auth:whoami &> /dev/null; then
        print_status "Heroku login verificado"
        return 0
    else
        print_warning "No hay login de Heroku activo"
        return 1
    fi
}

# Función para crear app de Heroku
create_heroku_app() {
    local blockchain=$1
    local app_name="kuchiuyas-${blockchain}"
    
    print_status "Creando app de Heroku: $app_name"
    
    if heroku apps:info $app_name &> /dev/null; then
        print_warning "App $app_name ya existe"
        return 0
    fi
    
    heroku create $app_name --region us --stack container
    print_status "App $app_name creada exitosamente"
    
    # Configurar variables de entorno básicas
    heroku config:set PROJECT_NAME="Kuchiuyas $blockchain" --app $app_name
    heroku config:set BLOCKCHAIN_TYPE="$blockchain" --app $app_name
    heroku config:set ENVIRONMENT="production" --app $app_name
    
    return 0
}

# Función para configurar variables de entorno
setup_environment_vars() {
    local blockchain=$1
    local app_name="kuchiuyas-${blockchain}"
    
    print_status "Configurando variables de entorno para $blockchain"
    
    # Cargar archivo de configuración
    if [ -f "config/multi_blockchain.env" ]; then
        # Leer variables específicas sin ejecutar el archivo
        ALGORAND_MAINNET_ALGOD_ADDRESS=$(grep "^ALGORAND_MAINNET_ALGOD_ADDRESS=" config/multi_blockchain.env | cut -d'=' -f2 | tr -d '"')
        ALGORAND_MAINNET_INDEXER_ADDRESS=$(grep "^ALGORAND_MAINNET_INDEXER_ADDRESS=" config/multi_blockchain.env | cut -d'=' -f2 | tr -d '"')
        ALGORAND_MAINNET_EXPLORER=$(grep "^ALGORAND_MAINNET_EXPLORER=" config/multi_blockchain.env | cut -d'=' -f2 | tr -d '"')
        IPFS_PROVIDER=$(grep "^IPFS_PROVIDER=" config/multi_blockchain.env | cut -d'=' -f2 | tr -d '"')
        OPENAI_MODEL=$(grep "^OPENAI_MODEL=" config/multi_blockchain.env | cut -d'=' -f2 | tr -d '"')
        STABLE_DIFFUSION_MODEL=$(grep "^STABLE_DIFFUSION_MODEL=" config/multi_blockchain.env | cut -d'=' -f2 | tr -d '"')
    else
        print_warning "Archivo multi_blockchain.env no encontrado"
        return 1
    fi
    
    # Configurar variables específicas del blockchain
    case $blockchain in
        "algorand")
            heroku config:set ALGORAND_NETWORK="mainnet" --app $app_name
            heroku config:set ALGORAND_ALGOD_ADDRESS="$ALGORAND_MAINNET_ALGOD_ADDRESS" --app $app_name
            heroku config:set ALGORAND_INDEXER_ADDRESS="$ALGORAND_MAINNET_INDEXER_ADDRESS" --app $app_name
            heroku config:set ALGORAND_EXPLORER="$ALGORAND_MAINNET_EXPLORER" --app $app_name
            ;;
        "solana")
            heroku config:set SOLANA_NETWORK="mainnet" --app $app_name
            heroku config:set SOLANA_RPC_URL="$SOLANA_MAINNET_RPC_URL" --app $app_name
            heroku config:set SOLANA_EXPLORER="$SOLANA_MAINNET_EXPLORER" --app $app_name
            ;;
        "polygon")
            heroku config:set POLYGON_NETWORK="mainnet" --app $app_name
            heroku config:set POLYGON_RPC_URL="$POLYGON_MAINNET_RPC_URL" --app $app_name
            heroku config:set POLYGON_EXPLORER="$POLYGON_MAINNET_EXPLORER" --app $app_name
            heroku config:set POLYGON_CHAIN_ID="$POLYGON_MAINNET_CHAIN_ID" --app $app_name
            ;;
        "cardano")
            heroku config:set CARDANO_NETWORK="mainnet" --app $app_name
            heroku config:set CARDANO_RPC_URL="$CARDANO_MAINNET_RPC_URL" --app $app_name
            heroku config:set CARDANO_EXPLORER="$CARDANO_MAINNET_EXPLORER" --app $app_name
            ;;
    esac
    
    # Configurar variables comunes
    heroku config:set IPFS_PROVIDER="$IPFS_PROVIDER" --app $app_name
    heroku config:set OPENAI_MODEL="$OPENAI_MODEL" --app $app_name
    heroku config:set STABLE_DIFFUSION_MODEL="$STABLE_DIFFUSION_MODEL" --app $app_name
    
    print_status "Variables de entorno configuradas para $blockchain"
}

# Función para configurar add-ons de Heroku
setup_addons() {
    local blockchain=$1
    local app_name="kuchiuyas-${blockchain}"
    
    print_status "Configurando add-ons para $blockchain"
    
    # PostgreSQL - solo si no existe
    if ! heroku addons --app $app_name | grep -q "heroku-postgresql"; then
        heroku addons:create heroku-postgresql:essential-0 --app $app_name
    else
        print_status "PostgreSQL ya existe en $app_name"
    fi
    
    # Redis - solo si no existe
    if ! heroku addons --app $app_name | grep -q "heroku-redis"; then
        heroku addons:create heroku-redis:mini --app $app_name
    else
        print_status "Redis ya existe en $app_name"
    fi
    
    # Logging - solo si no existe
    if ! heroku addons --app $app_name | grep -q "papertrail"; then
        heroku addons:create papertrail:choklad --app $app_name
    else
        print_status "Papertrail ya existe en $app_name"
    fi
    
    # Monitoring - solo si no existe
    if ! heroku addons --app $app_name | grep -q "scout"; then
        heroku addons:create scout:chair --app $app_name
    else
        print_status "Scout ya existe en $app_name"
    fi
    
    print_status "Add-ons configurados para $blockchain"
}

# Función para configurar dominio personalizado
setup_domain() {
    local blockchain=$1
    local app_name="kuchiuyas-${blockchain}"
    
    print_status "Configurando dominio para $blockchain"
    
    # Agregar dominio personalizado si existe
    if [ ! -z "$DOMAIN" ]; then
        heroku domains:add "$blockchain.$DOMAIN" --app $app_name
        print_status "Dominio $blockchain.$DOMAIN configurado"
    fi
    
    # Configurar SSL
    heroku certs:auto:enable --app $app_name
    
    print_status "SSL configurado para $blockchain"
}

# Función para configurar CI/CD
setup_cicd() {
    local blockchain=$1
    local app_name="kuchiuyas-${blockchain}"
    
    print_status "Configurando CI/CD para $blockchain"
    
    # Habilitar GitHub integration
    heroku pipelines:create "kuchiuyas-$blockchain" --app $app_name --stage production
    
    # Configurar auto-deploy
    heroku pipelines:connect "kuchiuyas-$blockchain" --repo "panacea-icono/kuchiuyas"
    
    print_status "CI/CD configurado para $blockchain"
}

# Función para verificar estado de la app
check_app_status() {
    local blockchain=$1
    local app_name="kuchiuyas-${blockchain}"
    
    print_status "Verificando estado de $app_name"
    
    # Verificar que la app existe
    if ! heroku apps:info $app_name &> /dev/null; then
        print_error "App $app_name no existe"
        return 1
    fi
    
    # Verificar variables de entorno
    print_status "Variables de entorno:"
    heroku config --app $app_name | grep -E "(BLOCKCHAIN|ALGORAND|SOLANA|POLYGON|CARDANO)"
    
    # Verificar add-ons
    print_status "Add-ons instalados:"
    heroku addons --app $app_name
    
    # Verificar logs recientes
    print_status "Logs recientes:"
    heroku logs --tail --num 10 --app $app_name
    
    return 0
}

# Función principal
main() {
    print_header "Configuración de Heroku Multi-Blockchain para Kuchiuyas"
    
    # Verificar herramientas necesarias
    print_status "Verificando herramientas necesarias..."
    
    check_tool "heroku" || exit 1
    check_tool "docker" || exit 1
    check_tool "git" || exit 1
    
    # Verificar login de Heroku
    if ! check_heroku_login; then
        print_warning "Por favor, inicia sesión en Heroku:"
        print_status "heroku login"
        exit 1
    fi
    
    # Lista de blockchains a configurar
    blockchains=("algorand" "solana" "polygon" "cardano")
    
    for blockchain in "${blockchains[@]}"; do
        print_header "Configurando $blockchain"
        
        # Crear app
        create_heroku_app $blockchain
        
        # Configurar variables de entorno
        setup_environment_vars $blockchain
        
        # Configurar add-ons
        setup_addons $blockchain
        
        # Configurar dominio (opcional)
        if [ ! -z "$DOMAIN" ]; then
            setup_domain $blockchain
        fi
        
        # Configurar CI/CD
        setup_cicd $blockchain
        
        # Verificar estado
        check_app_status $blockchain
        
        print_status "$blockchain configurado exitosamente"
        echo
    done
    
    print_header "Configuración Completada"
    print_status "Todas las apps de Heroku han sido configuradas"
    print_status "Próximos pasos:"
    print_status "1. Configurar secretos en cada app"
    print_status "2. Desplegar código"
    print_status "3. Configurar monitoreo"
    print_status "4. Probar integración"
}

# Función de ayuda
show_help() {
    echo "Uso: $0 [OPCIONES]"
    echo
    echo "Opciones:"
    echo "  -h, --help     Mostrar esta ayuda"
    echo "  -b, --blockchain BLOCKCHAIN  Configurar solo un blockchain específico"
    echo "  -s, --status   Verificar estado de todas las apps"
    echo "  -c, --clean    Limpiar apps de Heroku"
    echo
    echo "Blockchains soportados:"
    echo "  algorand, solana, polygon, cardano"
    echo
    echo "Ejemplos:"
    echo "  $0                    # Configurar todos los blockchains"
    echo "  $0 -b algorand       # Configurar solo Algorand"
    echo "  $0 -s                 # Verificar estado"
}

# Función para limpiar
cleanup() {
    print_header "Limpiando apps de Heroku"
    
    blockchains=("algorand" "solana" "polygon" "cardano")
    
    for blockchain in "${blockchains[@]}"; do
        local app_name="kuchiuyas-${blockchain}"
        
        if heroku apps:info $app_name &> /dev/null; then
            print_warning "Eliminando app $app_name"
            heroku apps:destroy $app_name --confirm $app_name
        fi
    done
    
    print_status "Limpieza completada"
}

# Función para verificar estado
check_status() {
    print_header "Verificando estado de todas las apps"
    
    blockchains=("algorand" "solana" "polygon" "cardano")
    
    for blockchain in "${blockchains[@]}"; do
        local app_name="kuchiuyas-${blockchain}"
        check_app_status $blockchain
        echo
    done
}

# Parsear argumentos de línea de comandos
while [[ $# -gt 0 ]]; do
    case $1 in
        -h|--help)
            show_help
            exit 0
            ;;
        -b|--blockchain)
            BLOCKCHAIN="$2"
            shift 2
            ;;
        -s|--status)
            check_status
            exit 0
            ;;
        -c|--clean)
            cleanup
            exit 0
            ;;
        *)
            print_error "Opción desconocida: $1"
            show_help
            exit 1
            ;;
    esac
done

# Definir lista de blockchains soportados
blockchains=("algorand" "solana" "polygon" "cardano")

# Ejecutar función principal
if [ ! -z "$BLOCKCHAIN" ]; then
    # Configurar solo un blockchain específico
    if [[ " ${blockchains[@]} " =~ " ${BLOCKCHAIN} " ]]; then
        print_header "Configurando solo $BLOCKCHAIN"
        create_heroku_app $BLOCKCHAIN
        setup_environment_vars $BLOCKCHAIN
        setup_addons $BLOCKCHAIN
        setup_cicd $BLOCKCHAIN
        check_app_status $BLOCKCHAIN
        print_status "$BLOCKCHAIN configurado exitosamente"
    else
        print_error "Blockchain no soportado: $BLOCKCHAIN"
        exit 1
    fi
else
    # Configurar todos los blockchains
    main
fi

print_status "Script completado exitosamente"
