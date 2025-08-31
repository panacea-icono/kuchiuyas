# 🚀 DESPLIEGUE AUTOMÁTICO - KUCHIUYAS + HOSTINGER

## 📋 Resumen Ejecutivo

**Kuchiuyas** está configurado para despliegue automático desde GitHub a Hostinger usando SSH y GitHub Actions. El sistema integra los repositorios `kuchiuyas` y `kuchiuyasM` en un monorepo con despliegue automático.

## ⚡ Inicio Rápido

### Ejecutar Configuración Completa
```bash
# Ejecutar todo el proceso de configuración
./scripts/ejecutar-todo.sh

# Seleccionar opción 4: "Ejecutar TODO (recomendado)"
```

### Configuración Manual por Pasos
```bash
# 1. Configurar SSH para Hostinger
./scripts/setup-ssh-hostinger.sh

# 2. Fusionar repositorios y configurar despliegue
./scripts/fusionar-y-desplegar.sh

# 3. Verificar estado
./scripts/ejecutar-todo.sh
# Seleccionar opción 5: "Ver estado actual"
```

## 🔐 Configuración SSH

### Requisitos Previos
1. **SSH habilitado** en Hostinger (hPanel > SSH Access)
2. **Acceso al servidor** con usuario y puerto SSH
3. **Repositorio GitHub** configurado

### Información Necesaria
- **Hostname/IP**: `tu-servidor.hostinger.com`
- **Usuario SSH**: `tu_usuario_hostinger`
- **Puerto SSH**: `65002` (típico en Hostinger)
- **Ruta WordPress**: `~/domains/kuchiuyas.com/public_html/wp-content/themes/kuchiuyas-theme`

## 🔗 Fusión de Repositorios

### Estructura del Monorepo
```
kuchiuyas/
├── packages/kuchiuyasM/     # Contenido de kuchiuyasM
├── src/                     # Código fuente principal
├── web/                     # Aplicación web
├── wordpress/               # Temas y plugins
└── .github/workflows/       # GitHub Actions
```

### Comandos de Mantenimiento
```bash
# Actualizar subtree desde kuchiuyasM
git subtree pull --prefix=packages/kuchiuyasM kuchiuyasM main --squash

# Ver remotes configurados
git remote -v

# Ver estado del subtree
ls -la packages/kuchiuyasM/
```

## 🚀 Despliegue Automático

### Flujo de Despliegue
1. **Push a main** → Trigger del workflow
2. **Build** → Construcción de la aplicación
3. **Deploy** → SSH a Hostinger + git pull
4. **Verificación** → Permisos y limpieza

### Secretos de GitHub Actions
```bash
# Configurar en: Settings > Secrets and variables > Actions

HOSTINGER_HOST=tu-servidor.hostinger.com
HOSTINGER_USER=tu-usuario-ssh
HOSTINGER_PORT=65002
HOSTINGER_SSH_KEY=contenido-de-tu-clave-privada
WEB_ROOT=~/domains/kuchiuyas.com/public_html/wp-content/themes/kuchiuyas-theme
```

### Verificar Despliegue
```bash
# Conectar al servidor
ssh hostinger-kuchiuyas

# Ver logs de despliegue
tail -f /tmp/kuchiuyas-deploy.log

# Verificar estado del repositorio
cd ~/domains/kuchiuyas.com/public_html/wp-content/themes/kuchiuyas-theme
git status
```

## 🛠️ Scripts Disponibles

### Scripts Principales
- **`ejecutar-todo.sh`** - Script principal con menú interactivo
- **`setup-ssh-hostinger.sh`** - Configuración SSH automática
- **`fusionar-y-desplegar.sh`** - Fusión de repos + GitHub Actions
- **`deploy-integrado.sh`** - Despliegue completo con Docker

### Scripts de Utilidad
- **`fusionar-repos.sh`** - Solo fusión de repositorios
- **`deploy-manual.sh`** - Despliegue manual vía SSH
- **`setup-inicial.sh`** - Configuración inicial del proyecto

## 📁 Estructura del Proyecto

```
kuchiuyas/
├── 📁 .github/workflows/          # GitHub Actions
│   └── deploy-hostinger.yml      # Workflow de despliegue
├── 📁 scripts/                    # Scripts de automatización
│   ├── ejecutar-todo.sh          # Script principal
│   ├── setup-ssh-hostinger.sh    # Configuración SSH
│   └── fusionar-y-desplegar.sh   # Fusión + Despliegue
├── 📁 config/                     # Archivos de configuración
│   ├── hostinger.env             # Config SSH (generado)
│   └── deploy.config             # Config despliegue
├── 📁 packages/                   # Módulos del proyecto
│   └── kuchiuyasM/               # Subtree de kuchiuyasM
├── 📁 web-root/                   # Estructura WordPress
│   └── hooks/                     # Webhook de despliegue
└── 📁 docs/                       # Documentación
    └── SSH_HOSTINGER_SETUP.md    # Guía SSH detallada
```

## 🔄 Comandos de Despliegue

### Despliegue Automático (Recomendado)
```bash
# Hacer push para trigger automático
git add .
git commit -m "Actualización del sitio"
git push origin main

# Verificar workflow en GitHub Actions
# https://github.com/panacea-icono/kuchiuyas/actions
```

### Despliegue Manual
```bash
# Conectar al servidor
ssh hostinger-kuchiuyas

# Navegar al directorio del tema
cd ~/domains/kuchiuyas.com/public_html/wp-content/themes/kuchiuyas-theme

# Actualizar código
git fetch --all
git reset --hard origin/main

# Aplicar permisos
find . -type d -exec chmod 755 {} \;
find . -type f -exec chmod 644 {} \;
```

## 🚨 Solución de Problemas

### Error: "Permission denied (publickey)"
```bash
# Verificar clave SSH
ls -la ~/.ssh/hostinger_key*

# Verificar permisos
chmod 600 ~/.ssh/hostinger_key
chmod 644 ~/.ssh/hostinger_key.pub

# Probar conexión con verbose
ssh -v hostinger-kuchiuyas
```

### Error: "Connection refused"
```bash
# Verificar puerto SSH
ssh tu_usuario@tu-servidor -p 65002

# Verificar SSH habilitado en Hostinger
# hPanel > SSH Access > Enable
```

### Workflow no se ejecuta
```bash
# Verificar secretos en GitHub
# Settings > Secrets and variables > Actions

# Verificar archivo de workflow
# .github/workflows/deploy-hostinger.yml
```

## 📊 Monitoreo y Logs

### Logs del Sistema
```bash
# Logs de despliegue
tail -f /tmp/kuchiuyas-deploy.log

# Logs de GitHub Actions
# Ver en la pestaña Actions del repositorio

# Logs del servidor
ssh hostinger-kuchiuyas "tail -f /var/log/auth.log"
```

### Estado de los Servicios
```bash
# Verificar conexión SSH
ssh hostinger-kuchiuyas "echo 'Servidor activo'"

# Verificar repositorio
ssh hostinger-kuchiuyas "cd ~/domains/kuchiuyas.com/public_html/wp-content/themes/kuchiuyas-theme && git status"

# Verificar permisos
ssh hostinger-kuchiuyas "ls -la ~/domains/kuchiuyas.com/public_html/wp-content/themes/kuchiuyas-theme/"
```

## 🔐 Seguridad

### Recomendaciones
1. **Nunca** compartir claves SSH privadas
2. Usar **deploy keys** en lugar de claves de usuario
3. Limitar acceso SSH por IP si es posible
4. Cambiar claves periódicamente
5. Usar claves de **4096 bits** o más

### Deploy Keys (Alternativa)
```bash
# En lugar de agregar la clave a tu cuenta GitHub
# Ve a tu repositorio > Settings > Deploy keys > Add deploy key
# Esto es más seguro para despliegues automáticos
```

## 📈 Escalabilidad

### Futuras Mejoras
1. **Múltiples entornos** (staging, producción)
2. **Rollback automático** en caso de errores
3. **Notificaciones** (Slack, email, Discord)
4. **Tests automáticos** antes del despliegue
5. **Respaldos automáticos** antes del despliegue

### Configuración Avanzada
```bash
# Variables de entorno adicionales
DEPLOY_ENVIRONMENT=production
NOTIFICATION_WEBHOOK=https://hooks.slack.com/...
BACKUP_BEFORE_DEPLOY=true
AUTO_ROLLBACK_ON_ERROR=true
```

## 🎯 Checklist de Verificación

### Configuración SSH
- [ ] SSH habilitado en Hostinger
- [ ] Clave SSH generada localmente
- [ ] Configuración SSH creada (`~/.ssh/config`)
- [ ] Conexión SSH funcionando

### Repositorios
- [ ] Repositorio principal clonado
- [ ] Remote kuchiuyasM agregado
- [ ] Subtree kuchiuyasM creado
- [ ] Estructura de directorios correcta

### GitHub Actions
- [ ] Workflow de despliegue creado
- [ ] Secretos configurados
- [ ] Permisos de repositorio correctos
- [ ] Trigger de despliegue funcionando

### Despliegue
- [ ] Código desplegado en Hostinger
- [ ] Permisos de archivos correctos
- [ ] Sitio web funcionando
- [ ] Logs de despliegue disponibles

---

## 🚀 ¡Listo para Desplegar!

Tu sistema Kuchiuyas está configurado para despliegue automático. Solo necesitas:

1. **Ejecutar** `./scripts/ejecutar-todo.sh`
2. **Configurar** secretos en GitHub Actions
3. **Hacer push** para activar el despliegue automático

**¡El futuro del despliegue está aquí! 🎉**
