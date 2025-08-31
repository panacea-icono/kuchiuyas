#!/bin/bash

# Script de Verificación del Sistema - Kuchiuyas
# Verifica el estado completo del sistema integrado

set -e

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
NC='\033[0m'

echo -e "${PURPLE}🔍 VERIFICACIÓN COMPLETA DEL SISTEMA KUCHIUYAS${NC}"
echo "=================================================="
echo ""

# Función para verificar directorios
check_directories() {
    echo -e "${BLUE}📁 Verificando estructura de directorios...${NC}"
    
    local dirs=(
        ".github/workflows"
        "scripts"
        "config"
        "packages/kuchiuyasM"
        "packages/kuchiuyasM/src"
        "packages/kuchiuyasM/config"
        "packages/kuchiuyasM/docs"
        "packages/kuchiuyasM/scripts"
        "web-root"
        "web-root/hooks"
        "nginx"
        "monitoring"
        "docs"
    )
    
    local all_exist=true
    
    for dir in "${dirs[@]}"; do
        if [ -d "$dir" ]; then
            echo -e "  ${GREEN}✅ $dir${NC}"
        else
            echo -e "  ${RED}❌ $dir${NC}"
            all_exist=false
        fi
    done
    
    if [ "$all_exist" = true ]; then
        echo -e "${GREEN}✅ Todos los directorios están presentes${NC}"
    else
        echo -e "${RED}❌ Faltan algunos directorios${NC}"
    fi
    
    echo ""
}

# Función para verificar archivos críticos
check_critical_files() {
    echo -e "${BLUE}📄 Verificando archivos críticos...${NC}"
    
    local files=(
        ".github/workflows/deploy-hostinger.yml"
        "scripts/ejecutar-todo.sh"
        "scripts/fusionar-y-desplegar.sh"
        "scripts/setup-ssh-hostinger.sh"
        "config/project.config"
        "config/deploy.config"
        "packages/kuchiuyasM/README.md"
        "packages/kuchiuyasM/src/ai_processor.py"
        "packages/kuchiuyasM/config/ai_config.py"
        "packages/kuchiuyasM/scripts/integrate.py"
        "main.py"
        "docker-compose.yml"
        "Dockerfile"
        "nginx/nginx.conf"
        "monitoring/prometheus.yml"
        "README.md"
        "README_DESPLIEGUE.md"
        "DESPLIEGUE_COMPLETO.md"
    )
    
    local all_exist=true
    
    for file in "${files[@]}"; do
        if [ -f "$file" ]; then
            echo -e "  ${GREEN}✅ $file${NC}"
        else
            echo -e "  ${RED}❌ $file${NC}"
            all_exist=false
        fi
    done
    
    if [ "$all_exist" = true ]; then
        echo -e "${GREEN}✅ Todos los archivos críticos están presentes${NC}"
    else
        echo -e "${RED}❌ Faltan algunos archivos críticos${NC}"
    fi
    
    echo ""
}

# Función para verificar repositorio Git
check_git_repo() {
    echo -e "${BLUE}🔗 Verificando repositorio Git...${NC}"
    
    if [ -d ".git" ]; then
        echo -e "  ${GREEN}✅ Repositorio Git inicializado${NC}"
        
        # Verificar rama actual
        local current_branch=$(git branch --show-current)
        echo -e "  ${BLUE}📋 Rama actual: $current_branch${NC}"
        
        # Verificar remotes
        if git remote | grep -q "origin"; then
            echo -e "  ${GREEN}✅ Remote origin configurado${NC}"
            local origin_url=$(git remote get-url origin)
            echo -e "  ${BLUE}🔗 URL: $origin_url${NC}"
        else
            echo -e "  ${RED}❌ Remote origin no configurado${NC}"
        fi
        
        # Verificar estado
        if git status --porcelain | grep -q .; then
            echo -e "  ${YELLOW}⚠️  Hay cambios sin commitear${NC}"
            git status --short
        else
            echo -e "  ${GREEN}✅ Repositorio limpio${NC}"
        fi
        
    else
        echo -e "  ${RED}❌ No es un repositorio Git${NC}"
    fi
    
    echo ""
}

# Función para verificar permisos de scripts
check_script_permissions() {
    echo -e "${BLUE}🔐 Verificando permisos de scripts...${NC}"
    
    local scripts=(
        "scripts/ejecutar-todo.sh"
        "scripts/fusionar-y-desplegar.sh"
        "scripts/setup-ssh-hostinger.sh"
        "scripts/deploy-integrado.sh"
        "scripts/verificar-sistema.sh"
        "main.py"
    )
    
    local all_executable=true
    
    for script in "${scripts[@]}"; do
        if [ -f "$script" ]; then
            if [ -x "$script" ]; then
                echo -e "  ${GREEN}✅ $script (ejecutable)${NC}"
            else
                echo -e "  ${RED}❌ $script (no ejecutable)${NC}"
                all_executable=false
            fi
        fi
    done
    
    if [ "$all_executable" = true ]; then
        echo -e "${GREEN}✅ Todos los scripts son ejecutables${NC}"
    else
        echo -e "${RED}❌ Algunos scripts no son ejecutables${NC}"
    fi
    
    echo ""
}

# Función para verificar configuración
check_configuration() {
    echo -e "${BLUE}⚙️  Verificando configuración...${NC}"
    
    # Verificar archivo de configuración principal
    if [ -f "config/project.config" ]; then
        echo -e "  ${GREEN}✅ Configuración principal presente${NC}"
        
        # Verificar variables importantes
        local host=$(grep "^HOSTINGER_HOST=" config/project.config | cut -d'=' -f2)
        local user=$(grep "^HOSTINGER_USER=" config/project.config | cut -d'=' -f2)
        
        if [ "$host" != "tu-servidor.hostinger.com" ]; then
            echo -e "  ${GREEN}✅ Hostinger configurado: $host${NC}"
        else
            echo -e "  ${YELLOW}⚠️  Hostinger no configurado (valor por defecto)${NC}"
        fi
        
        if [ "$user" != "tu_usuario_hostinger" ]; then
            echo -e "  ${GREEN}✅ Usuario configurado: $user${NC}"
        else
            echo -e "  ${YELLOW}⚠️  Usuario no configurado (valor por defecto)${NC}"
        fi
        
    else
        echo -e "  ${RED}❌ Archivo de configuración principal no encontrado${NC}"
    fi
    
    echo ""
}

# Función para verificar módulo kuchiuyasM
check_kuchiuyasM_module() {
    echo -e "${BLUE}🧠 Verificando módulo kuchiuyasM...${NC}"
    
    if [ -d "packages/kuchiuyasM" ]; then
        echo -e "  ${GREEN}✅ Directorio kuchiuyasM presente${NC}"
        
        # Verificar archivos del módulo
        local module_files=(
            "README.md"
            "src/ai_processor.py"
            "config/ai_config.py"
            "scripts/integrate.py"
        )
        
        local all_files_exist=true
        for file in "${module_files[@]}"; do
            if [ -f "packages/kuchiuyasM/$file" ]; then
                echo -e "    ${GREEN}✅ $file${NC}"
            else
                echo -e "    ${RED}❌ $file${NC}"
                all_files_exist=false
            fi
        done
        
        if [ "$all_files_exist" = true ]; then
            echo -e "  ${GREEN}✅ Módulo kuchiuyasM completo${NC}"
        else
            echo -e "  ${RED}❌ Módulo kuchiuyasM incompleto${NC}"
        fi
        
    else
        echo -e "  ${RED}❌ Módulo kuchiuyasM no encontrado${NC}"
    fi
    
    echo ""
}

# Función para verificar GitHub Actions
check_github_actions() {
    echo -e "${BLUE}🔄 Verificando GitHub Actions...${NC}"
    
    if [ -f ".github/workflows/deploy-hostinger.yml" ]; then
        echo -e "  ${GREEN}✅ Workflow de despliegue presente${NC}"
        
        # Verificar contenido del workflow
        if grep -q "deploy-hostinger" ".github/workflows/deploy-hostinger.yml"; then
            echo -e "  ${GREEN}✅ Workflow configurado correctamente${NC}"
        else
            echo -e "  ${RED}❌ Workflow mal configurado${NC}"
        fi
        
    else
        echo -e "  ${RED}❌ Workflow de GitHub Actions no encontrado${NC}"
    fi
    
    echo ""
}

# Función para mostrar resumen
show_summary() {
    echo -e "${PURPLE}📊 RESUMEN DE VERIFICACIÓN${NC}"
    echo "=========================================="
    echo ""
    
    # Contar archivos y directorios
    local total_files=$(find . -type f -name "*.sh" -o -name "*.py" -o -name "*.yml" -o -name "*.md" -o -name "*.config" | wc -l)
    local total_dirs=$(find . -type d | wc -l)
    
    echo -e "${BLUE}📈 Estadísticas del proyecto:${NC}"
    echo "  📁 Directorios: $total_dirs"
    echo "  📄 Archivos: $total_files"
    echo ""
    
    echo -e "${BLUE}🎯 Estado del sistema:${NC}"
    echo "  🔗 Repositorio Git: $(git status --porcelain >/dev/null 2>&1 && echo "Configurado" || echo "No configurado")"
    echo "  🧠 Módulo kuchiuyasM: $(test -d packages/kuchiuyasM && echo "Presente" || echo "Ausente")"
    echo "  🚀 GitHub Actions: $(test -f .github/workflows/deploy-hostinger.yml && echo "Configurado" || echo "No configurado")"
    echo "  ⚙️  Configuración: $(test -f config/project.config && echo "Presente" || echo "Ausente")"
    echo ""
    
    echo -e "${GREEN}✅ Verificación completada${NC}"
}

# Función principal
main() {
    echo -e "${BLUE}🚀 Iniciando verificación del sistema...${NC}"
    echo ""
    
    check_directories
    check_critical_files
    check_git_repo
    check_script_permissions
    check_configuration
    check_kuchiuyasM_module
    check_github_actions
    
    show_summary
}

# Ejecutar función principal
main "$@"
