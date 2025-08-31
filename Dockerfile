# Dockerfile para Kuchiuyas - Sistema Integrado
# Combina kuchiuya_Flow + kuchiuyas_ai + WordPress + Despliegue Automático

FROM python:3.11-slim

# Metadatos
LABEL maintainer="Panacea Icono S.A."
LABEL description="Sistema Integrado Kuchiuyas"
LABEL version="1.0.0"

# Variables de entorno
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV DEBIAN_FRONTEND=noninteractive

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    git \
    curl \
    wget \
    unzip \
    build-essential \
    libssl-dev \
    libffi-dev \
    libpq-dev \
    nodejs \
    npm \
    && rm -rf /var/lib/apt/lists/*

# Crear directorio de trabajo
WORKDIR /app

# Copiar requirements y instalar dependencias de Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar package.json e instalar dependencias de Node.js
COPY web/package*.json ./web/
RUN cd web && npm ci --only=production

# Copiar código de la aplicación
COPY . .

# Crear directorios necesarios
RUN mkdir -p logs data models uploads temp backups

# Configurar permisos
RUN chmod +x scripts/*.sh
RUN chmod +x main.py

# Exponer puertos
EXPOSE 8000 3000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:8000/health')" || exit 1

# Comando por defecto
CMD ["python", "main.py"]
