# 🔐 Configuración SSH en Hostinger - Guía Completa

## 📋 Resumen
Esta guía te permitirá configurar el acceso SSH a tu hosting en Hostinger y vincular tu repositorio de GitHub para despliegues automáticos.

## 🚀 Paso 1: Habilitar SSH en Hostinger

### 1.1 Acceder al Panel de Control
1. Ve a [hPanel de Hostinger](https://hpanel.hostinger.com/)
2. Inicia sesión con tus credenciales
3. Selecciona tu dominio **kuchiuyas.com**

### 1.2 Habilitar Acceso SSH
1. En el menú lateral, busca **"SSH Access"** o **"Acceso SSH"**
2. Haz clic en **"Enable"** o **"Habilitar"**
3. Anota la información que aparece:
   - **Hostname/IP**: `tu-servidor.hostinger.com`
   - **Puerto SSH**: `65002` (típico en Hostinger)
   - **Usuario SSH**: `tu_usuario_hostinger`

## 🔑 Paso 2: Generar Clave SSH

### 2.1 Desde hPanel (Recomendado)
1. En la sección **SSH Access**, busca **"Generate SSH Key"**
2. Haz clic en **"Generate New Key"**
3. Elige el tipo de clave: **RSA 4096 bits** (recomendado)
4. Haz clic en **"Generate"**
5. **IMPORTANTE**: Copia y guarda la **clave privada** en un lugar seguro
6. Copia la **clave pública** (termina en `.pub`)

### 2.2 Desde tu Computadora Local (Alternativo)
```bash
# Generar clave SSH
ssh-keygen -t rsa -b 4096 -C "tu-email@ejemplo.com" -f ~/.ssh/hostinger_key

# Ver la clave pública
cat ~/.ssh/hostinger_key.pub

# Ver la clave privada
cat ~/.ssh/hostinger_key
```

## 🔗 Paso 3: Agregar Clave a GitHub

### 3.1 Acceder a GitHub
1. Ve a [GitHub.com](https://github.com) e inicia sesión
2. Haz clic en tu **avatar** (esquina superior derecha)
3. Selecciona **"Settings"**

### 3.2 Agregar Clave SSH
1. En el menú lateral, haz clic en **"SSH and GPG keys"**
2. Haz clic en **"New SSH key"**
3. Completa los campos:
   - **Title**: `Hostinger - kuchiuyas.com`
   - **Key type**: `Authentication Key`
   - **Key**: Pega tu **clave pública** SSH
4. Haz clic en **"Add SSH key"**

### 3.3 Verificar Conexión
```bash
# Probar conexión SSH a GitHub
ssh -T git@github.com

# Deberías ver: "Hi USERNAME! You've successfully authenticated..."
```

## 🖥️ Paso 4: Acceder por SSH a Hostinger

### 4.1 Desde Terminal (macOS/Linux)
```bash
# Conectar por SSH
ssh tu_usuario@tu-servidor.hostinger.com -p 65002

# Ejemplo:
ssh kuchiuyas@kuchiuyas.hostinger.com -p 65002
```

### 4.2 Desde PuTTY (Windows)
1. Descarga e instala [PuTTY](https://www.putty.org/)
2. Abre PuTTY y configura:
   - **Host Name**: `tu-servidor.hostinger.com`
   - **Port**: `65002`
   - **Connection type**: `SSH`
3. Haz clic en **"Open"**
4. Ingresa tu usuario y contraseña

### 4.3 Configurar Clave SSH en tu Computadora
```bash
# Crear archivo de configuración SSH
mkdir -p ~/.ssh
nano ~/.ssh/config

# Agregar esta configuración:
Host hostinger-kuchiuyas
    HostName tu-servidor.hostinger.com
    User tu_usuario_hostinger
    Port 65002
    IdentityFile ~/.ssh/hostinger_key
    IdentitiesOnly yes

# Guardar y salir (Ctrl+X, Y, Enter)

# Probar conexión
ssh hostinger-kuchiuyas
```

## 📁 Paso 5: Clonar Repositorio en Hostinger

### 5.1 Navegar al Directorio Correcto
```bash
# Conectarte por SSH
ssh hostinger-kuchiuyas

# Navegar al directorio de WordPress
cd ~/domains/kuchiuyas.com/public_html/wp-content/themes/

# Ver contenido actual
ls -la
```

### 5.2 Clonar el Repositorio
```bash
# Clonar repositorio principal
git clone git@github.com:panacea-icono/kuchiuyas.git kuchiuyas-theme

# Entrar al directorio
cd kuchiuyas-theme

# Verificar estado
git status
git remote -v
```

### 5.3 Configurar Git en el Servidor
```bash
# Configurar usuario Git
git config user.name "Kuchiuyas Deploy"
git config user.email "deploy@kuchiuyas.com"

# Verificar configuración
git config --list
```

## 🔄 Paso 6: Configurar Despliegue Automático

### 6.1 Configurar GitHub Actions
1. En tu repositorio de GitHub, ve a **Settings > Secrets and variables > Actions**
2. Agrega los siguientes secretos:

```bash
# Secretos necesarios
HOSTINGER_HOST=tu-servidor.hostinger.com
HOSTINGER_USER=tu_usuario_hostinger
HOSTINGER_PORT=65002
HOSTINGER_SSH_KEY=contenido_de_tu_clave_privada
WEB_ROOT=~/domains/kuchiuyas.com/public_html/wp-content/themes/kuchiuyas-theme
```

### 6.2 Probar Despliegue
```bash
# En tu repositorio local, hacer push
git add .
git commit -m "Configuración inicial SSH"
git push origin main

# Verificar que se ejecute el workflow en GitHub Actions
```

## 🧪 Paso 7: Verificar Configuración

### 7.1 Verificar Conexión SSH
```bash
# Probar conexión desde tu computadora
ssh hostinger-kuchiuyas

# Deberías ver el prompt del servidor
[kuchiuyas@servidor ~]$
```

### 7.2 Verificar Acceso a Git
```bash
# En el servidor, probar acceso a GitHub
ssh -T git@github.com

# Deberías ver el mensaje de autenticación exitosa
```

### 7.3 Verificar Repositorio Clonado
```bash
# En el servidor, verificar el repositorio
cd ~/domains/kuchiuyas.com/public_html/wp-content/themes/kuchiuyas-theme
git status
git log --oneline -5
```

## 🚨 Solución de Problemas

### Error: "Permission denied (publickey)"
```bash
# Verificar que la clave esté en el servidor
ls -la ~/.ssh/

# Verificar permisos
chmod 700 ~/.ssh
chmod 600 ~/.ssh/id_rsa
chmod 644 ~/.ssh/id_rsa.pub

# Probar conexión con verbose
ssh -v hostinger-kuchiuyas
```

### Error: "Host key verification failed"
```bash
# Limpiar known_hosts
ssh-keygen -R tu-servidor.hostinger.com

# O agregar manualmente
ssh-keyscan -H tu-servidor.hostinger.com >> ~/.ssh/known_hosts
```

### Error: "Connection refused"
```bash
# Verificar puerto SSH
ssh tu_usuario@tu-servidor.hostinger.com -p 65002

# Verificar firewall del servidor
# Contactar soporte de Hostinger si persiste
```

## 📋 Checklist de Verificación

- [ ] SSH habilitado en Hostinger
- [ ] Clave SSH generada (pública y privada)
- [ ] Clave pública agregada a GitHub
- [ ] Conexión SSH funcionando
- [ ] Repositorio clonado en el servidor
- [ ] GitHub Actions configurado
- [ ] Despliegue automático funcionando

## 🔐 Seguridad

### Recomendaciones
1. **Nunca** compartas tu clave privada SSH
2. Usa claves de **4096 bits** o más
3. Cambia las claves periódicamente
4. Usa **deploy keys** en lugar de claves de usuario para repositorios específicos
5. Limita el acceso SSH por IP si es posible

### Deploy Keys (Alternativa)
```bash
# En lugar de agregar la clave a tu cuenta, puedes usar deploy keys
# Ve a tu repositorio > Settings > Deploy keys > Add deploy key
# Esto es más seguro para despliegues automáticos
```

## 📚 Comandos Útiles

### SSH
```bash
# Conectar con puerto específico
ssh -p 65002 usuario@servidor

# Conectar con archivo de configuración
ssh hostinger-kuchiuyas

# Transferir archivos
scp -P 65002 archivo.txt usuario@servidor:/ruta/destino/
```

### Git
```bash
# Ver remotes
git remote -v

# Agregar remote
git remote add origin git@github.com:usuario/repo.git

# Cambiar URL del remote
git remote set-url origin git@github.com:usuario/repo.git
```

### Monitoreo
```bash
# Ver conexiones SSH activas
who
w

# Ver logs de SSH
tail -f /var/log/auth.log
```

---

## 🎯 Próximos Pasos

1. **Configurar webhook** para despliegue automático
2. **Implementar CI/CD** con GitHub Actions
3. **Configurar monitoreo** del servidor
4. **Implementar respaldos automáticos**
5. **Configurar SSL/TLS** para el dominio

---

**¡Configuración SSH completada! Tu repositorio está listo para despliegues automáticos. 🚀**
