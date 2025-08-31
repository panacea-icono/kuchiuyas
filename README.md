# KUCHIUYAS - Sistema de Despliegue Automático

## Descripción
Sistema de despliegue automático desde GitHub a WordPress en Hostinger para Kuchiuyas.com

## Estructura del Proyecto
```
kuchiuyas/
├── .github/workflows/          # GitHub Actions para CI/CD
├── packages/                   # Módulos del proyecto
│   └── kuchiuyasM/           # Módulo funcional (futuro subtree)
├── web-root/                  # Estructura para WordPress
│   ├── themes/               # Temas personalizados
│   └── plugins/              # Plugins personalizados
├── scripts/                   # Scripts de despliegue
└── docs/                     # Documentación
```

## Flujo de Despliegue
1. **Fusión de Repos**: kuchiuyas + kuchiuyasM → monorepo
2. **Despliegue Automático**: GitHub Actions + SSH a Hostinger
3. **Webhook Alternativo**: Endpoint PHP para despliegue manual

## Configuración Requerida
- Repositorio principal: `github.com/panacea-icono/kuchiuyas`
- Repositorio secundario: `github.com/panacea-icono/kuchiuyasM`
- Hosting: Hostinger Business Web Hosting
- Despliegue: WordPress (tema personalizado)

## Comandos de Fusión
```bash
# Clonar repo principal
git clone git@github.com:panacea-icono/kuchiuyas.git
cd kuchiuyas

# Agregar repo secundario como remote
git remote add kuchiuyasM git@github.com:panacea-icono/kuchiuyasM.git
git fetch kuchiuyasM

# Fusionar como subtree
git subtree add --prefix=packages/kuchiuyasM kuchiuyasM main --squash
git push origin main
```

## Secretos GitHub Actions
- `HOSTINGER_HOST`: IP/hostname del servidor
- `HOSTINGER_USER`: Usuario SSH
- `HOSTINGER_PORT`: Puerto SSH (ej: 65002)
- `HOSTINGER_SSH_KEY`: Clave privada SSH
- `WEB_ROOT`: Ruta del tema en WordPress

