# 🚀 DESPLIEGUE COMPLETO - KUCHIUYAS INTEGRADO

## 📋 Resumen del Proyecto

**Kuchiuyas** es un sistema integrado que combina:
- 🤖 **kuchiuya_Flow**: Servicios de Inteligencia Artificial y flujos de trabajo
- 🧠 **kuchiuyas_ai**: Memoria contextual y modelos de AI
- 🌐 **WordPress**: Sistema de gestión de contenido
- 🚀 **Despliegue Automático**: CI/CD con GitHub Actions y Hostinger

## 🏗️ Arquitectura del Sistema

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Backend       │    │   WordPress     │
│   (Next.js)     │◄──►│   (FastAPI)     │◄──►│   (CMS)         │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Nginx         │    │   PostgreSQL    │    │   Redis         │
│   (Proxy)       │    │   (Database)    │    │   (Cache)       │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │
         ▼
┌─────────────────┐
│   Prometheus    │
│   (Monitoring)  │
└─────────────────┘
```

## 🚀 Inicio Rápido

### 1. Configuración Inicial
```bash
# Ejecutar script de configuración
./scripts/setup-inicial.sh

# Verificar estructura creada
ls -la
```

### 2. Despliegue Completo
```bash
# Desplegar todo el sistema
./scripts/deploy-integrado.sh --full

# O desplegar por componentes
./scripts/deploy-integrado.sh --docker      # Solo Docker
./scripts/deploy-integrado.sh --wordpress   # Solo WordPress
./scripts/deploy-integrado.sh --ai          # Solo AI
```

### 3. Verificar Servicios
```bash
# Estado de los servicios
docker-compose ps

# Logs en tiempo real
docker-compose logs -f

# Health check
curl http://localhost/health
```

## 📁 Estructura del Proyecto

```
kuchiuyas/
├── 📁 .github/workflows/          # GitHub Actions
├── 📁 ai/                         # Servicios de AI
│   ├── models/                    # Modelos entrenados
│   ├── training/                  # Datos de entrenamiento
│   └── memoria_contextual/        # Memoria contextual
├── 📁 web/                        # Aplicación web
│   ├── pages/                     # Páginas Next.js
│   ├── components/                # Componentes React
│   └── styles/                    # Estilos CSS
├── 📁 wordpress/                  # WordPress
│   ├── themes/                    # Temas personalizados
│   ├── plugins/                   # Plugins
│   └── uploads/                   # Archivos subidos
├── 📁 src/                        # Código fuente Python
│   ├── api/                       # Endpoints de API
│   ├── services/                  # Lógica de negocio
│   └── models/                    # Modelos de datos
├── 📁 scripts/                    # Scripts de automatización
├── 📁 config/                     # Configuraciones
├── 📁 nginx/                      # Configuración de Nginx
├── 📁 monitoring/                 # Configuración de monitoreo
└── 📁 docs/                       # Documentación
```

## 🔧 Configuración

### Variables de Entorno
```bash
# Copiar archivo de ejemplo
cp config/integration.env.example config/integration.env

# Editar configuración
nano config/integration.env
```

### Configuración de Base de Datos
```bash
# PostgreSQL
DB_HOST=localhost
DB_NAME=kuchiuyas
DB_USER=kuchiuyas_user
DB_PASS=secure_password_here

# Redis
REDIS_HOST=localhost
REDIS_PORT=6379
```

### Configuración de WordPress
```bash
# Rutas de WordPress
WP_CONTENT_DIR=wordpress/
WP_THEME_DIR=wordpress/themes/
WP_PLUGIN_DIR=wordpress/plugins/
```

## 🌐 Servicios Disponibles

| Servicio | Puerto | URL | Descripción |
|----------|--------|-----|-------------|
| **Web App** | 3000 | http://localhost:3000 | Aplicación Next.js |
| **API** | 8000 | http://localhost:8000 | API FastAPI |
| **WordPress** | 8080 | http://localhost:8080 | CMS WordPress |
| **Nginx** | 80 | http://localhost | Proxy reverso |
| **Monitoreo** | 9090 | http://localhost:9090 | Prometheus |
| **Base de Datos** | 5432 | localhost:5432 | PostgreSQL |
| **Cache** | 6379 | localhost:6379 | Redis |

## 🔄 Flujo de Despliegue

### Despliegue Automático (GitHub Actions)
1. **Push a main** → Trigger del workflow
2. **Build** → Construcción de la aplicación
3. **Test** → Ejecución de tests
4. **Deploy** → Despliegue vía SSH a Hostinger
5. **Verificación** → Health check y monitoreo

### Despliegue Manual
```bash
# Conectar por SSH a Hostinger
ssh usuario@servidor -p puerto

# Navegar al directorio del tema
cd ~/domains/tu-dominio.com/public_html/wp-content/themes/kuchiuyas-theme

# Actualizar código
git fetch --all
git reset --hard origin/main
git submodule update --init --recursive

# Aplicar permisos
find . -type d -exec chmod 755 {} \;
find . -type f -exec chmod 644 {} \;
```

## 🛠️ Mantenimiento

### Logs del Sistema
```bash
# Logs de la aplicación
tail -f logs/kuchiuyas.log

# Logs de Docker
docker-compose logs -f kuchiuyas

# Logs de Nginx
docker-compose logs -f nginx
```

### Respaldos
```bash
# Respaldar base de datos
docker-compose exec postgres pg_dump -U kuchiuyas_user kuchiuyas > backup.sql

# Respaldar archivos
tar -czf backup-$(date +%Y%m%d).tar.gz wordpress/ data/ models/

# Respaldar configuración
cp -r config/ backups/config-$(date +%Y%m%d)/
```

### Monitoreo
```bash
# Estado de los servicios
docker-compose ps

# Uso de recursos
docker stats

# Métricas de Prometheus
curl http://localhost:9090/api/v1/query?query=up
```

## 🚨 Solución de Problemas

### Servicio no inicia
```bash
# Verificar logs
docker-compose logs [servicio]

# Reiniciar servicio
docker-compose restart [servicio]

# Reconstruir imagen
docker-compose build --no-cache [servicio]
```

### Error de permisos
```bash
# Corregir permisos
find . -type d -exec chmod 755 {} \;
find . -type f -exec chmod 644 {} \;

# Propietario correcto
chown -R www-data:www-data wordpress/
```

### Error de base de datos
```bash
# Verificar conexión
docker-compose exec postgres psql -U kuchiuyas_user -d kuchiuyas

# Reiniciar base de datos
docker-compose restart postgres
```

## 📚 Comandos Útiles

### Docker
```bash
# Iniciar servicios
docker-compose up -d

# Detener servicios
docker-compose down

# Ver logs
docker-compose logs -f

# Ejecutar comando en contenedor
docker-compose exec kuchiuyas python main.py
```

### Git
```bash
# Actualizar subtree
git subtree pull --prefix=packages/kuchiuyasM kuchiuyasM main --squash

# Ver estado
git status

# Ver remotes
git remote -v
```

### Sistema
```bash
# Verificar puertos en uso
netstat -tulpn | grep LISTEN

# Verificar procesos
ps aux | grep python

# Verificar espacio en disco
df -h
```

## 🔐 Seguridad

### Firewall
- Puerto 22 (SSH): Solo IPs autorizadas
- Puerto 80/443: Acceso público
- Puerto 5432: Solo localhost
- Puerto 6379: Solo localhost

### SSL/TLS
```bash
# Generar certificado autofirmado
openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
    -keyout ssl/key.pem -out ssl/cert.pem

# Configurar Nginx para HTTPS
# Descomentar sección HTTPS en nginx/nginx.conf
```

### Autenticación
- JWT para API
- OAuth2 para WordPress
- Rate limiting en Nginx
- Headers de seguridad

## 📈 Escalabilidad

### Horizontal
- Múltiples instancias de la API
- Load balancer con Nginx
- Base de datos con replicación
- Cache distribuido con Redis Cluster

### Vertical
- Aumentar recursos del servidor
- Optimizar consultas de base de datos
- Implementar cache en múltiples niveles
- Compresión y minificación de assets

## 🎯 Próximos Pasos

1. **Configurar dominio personalizado**
2. **Implementar SSL/TLS**
3. **Configurar respaldos automáticos**
4. **Implementar alertas de monitoreo**
5. **Optimizar rendimiento**
6. **Implementar tests automatizados**

## 📞 Soporte

- **Documentación**: `/docs/`
- **Issues**: GitHub Issues
- **Logs**: `/logs/`
- **Monitoreo**: http://localhost:9090

---

**¡Sistema Kuchiuyas Integrado listo para producción! 🎉**
