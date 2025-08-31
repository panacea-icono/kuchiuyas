# 🧠 kuchiuyasM - Sistema Integrado de Inteligencia Artificial

## 🎯 Descripción
**kuchiuyasM** es el módulo funcional de kuchiuyas que proporciona capacidades avanzadas de inteligencia artificial y procesamiento multimedia completo. Integra el sistema **Kuchiuya Flow** con capacidades de generación de texto, imágenes, voz y video.

## 🚀 Características Principales

### 🧠 **Sistema de IA Integrado**
- **Modelos de IA**: Procesamiento de lenguaje natural con Llama 3.1
- **Generación de Imágenes**: Stable Diffusion XL Turbo integrado
- **Síntesis de Voz**: ElevenLabs para voz natural
- **Generación de Video**: Text-to-video con Stable Video Diffusion
- **Memoria Contextual**: Sistema de memoria y aprendizaje persistente

### 🎨 **Generación Multimedia Completa**
- **Texto**: Generación de contenido filosófico libertario
- **Imágenes**: Creación artística con prompts personalizados
- **Audio**: Síntesis de voz con múltiples estilos
- **Video**: Producción automática de contenido audiovisual

### 🔗 **Integraciones Avanzadas**
- **Telegram Bot**: Bot inteligente para generación de contenido
- **Discord**: Integración con servidores de Discord
- **Slack**: Notificaciones y generación automática
- **GitHub**: Webhooks para automatización CI/CD

### 🏗️ **Arquitectura Modular**
- **Generadores**: Módulos especializados para cada tipo de contenido
- **Modelos**: Sistema de carga dinámica de modelos de IA
- **API REST**: Endpoints para integración externa
- **Monitoreo**: Métricas y logs estructurados

## 📁 Estructura del Proyecto

```
kuchiuyasM/
├── src/                    # Código fuente principal
│   ├── kuchiuya_ai_system.py    # Sistema principal de IA
│   └── ai_processor.py          # Procesador de IA (legacy)
├── generators/             # Generadores de contenido
│   ├── text_generator.py        # Generación de texto
│   ├── image_generator.py       # Generación de imágenes
│   ├── voice_generator.py       # Generación de voz
│   ├── video_builder.py         # Construcción de video
│   ├── nft_generator.py         # Generación de NFTs
│   └── ai_integration_system.py # Sistema de integración
├── config/                 # Configuraciones
│   ├── ai_config.json           # Configuración principal
│   └── ai_config.py             # Configuración Python
├── scripts/                # Scripts de utilidad
│   ├── integrate.py             # Script de integración
│   └── demo_ai_system.py       # Demostración del sistema
├── data/                   # Datos y memoria contextual
│   └── contexto_kuchi.txt      # Memoria del Dr. Agapito
├── models/                 # Modelos de IA (se descargan)
├── outputs/                # Contenido generado
├── logs/                   # Logs del sistema
└── temp/                   # Archivos temporales
```

## 🚀 Instalación y Configuración

### 1. **Requisitos del Sistema**
```bash
# Python 3.8+
python --version

# Dependencias del sistema
sudo apt-get install ffmpeg libsndfile1-dev
```

### 2. **Instalación de Dependencias**
```bash
cd packages/kuchiuyasM
pip install -r requirements.txt
```

### 3. **Configuración**
```bash
# Copiar configuración de ejemplo
cp config/ai_config.json.example config/ai_config.json

# Editar configuración
nano config/ai_config.json
```

## 🎮 Uso del Sistema

### **Script de Demostración**
```bash
# Demostración completa
python scripts/demo_ai_system.py --all

# Solo generación de texto
python scripts/demo_ai_system.py --text

# Solo generación de imágenes
python scripts/demo_ai_system.py --image

# Solo generación de voz
python scripts/demo_ai_system.py --voice

# Solo generación de video
python scripts/demo_ai_system.py --video
```

### **Uso Programático**
```python
import asyncio
from src.kuchiuya_ai_system import create_kuchiuya_ai_system

async def main():
    # Crear sistema de IA
    ai_system = await create_kuchiuya_ai_system()
    
    # Generar texto
    text = await ai_system.generate_text(
        "Explica la filosofía libertaria del Dr. Agapito"
    )
    
    # Generar imagen
    image_path = await ai_system.generate_image(
        "Un cerdo libertario revolucionario"
    )
    
    # Generar voz
    voice_path = await ai_system.generate_voice(
        "¡Los Porsuinus han triunfado!"
    )
    
    # Obtener estado del sistema
    status = await ai_system.get_system_status()
    print(status)

# Ejecutar
asyncio.run(main())
```

## 🔧 Configuración Avanzada

### **Modelos de IA**
```json
{
  "models": {
    "text": {
      "provider": "local",
      "model_name": "llama-3.1-8b-instruct",
      "max_length": 2048,
      "temperature": 0.7
    },
    "image": {
      "provider": "stable-diffusion",
      "model_name": "sdxl-turbo",
      "resolution": "1024x1024"
    }
  }
}
```

### **Integraciones**
```json
{
  "integrations": {
    "telegram": {
      "enabled": true,
      "token": "YOUR_BOT_TOKEN",
      "allowed_users": ["user1", "user2"]
    }
  }
}
```

## 📊 Monitoreo y Logs

### **Logs del Sistema**
```bash
# Ver logs en tiempo real
tail -f logs/kuchiuya_ai.log

# Buscar errores
grep "ERROR" logs/kuchiuya_ai.log

# Ver métricas
curl http://localhost:8001/metrics
```

### **Estado del Sistema**
```python
# Obtener estado completo
status = await ai_system.get_system_status()
print(f"Modelos cargados: {status['models']['loaded']}")
print(f"Generadores: {status['generators']['available']}")
```

## 🧪 Testing y Desarrollo

### **Ejecutar Tests**
```bash
# Tests unitarios
pytest tests/

# Tests de integración
pytest tests/integration/

# Cobertura de código
pytest --cov=src tests/
```

### **Desarrollo Local**
```bash
# Formatear código
black src/ scripts/

# Verificar tipos
mypy src/

# Linting
flake8 src/
```

## 🚀 Despliegue

### **Docker**
```bash
# Construir imagen
docker build -t kuchiuyas-ai .

# Ejecutar contenedor
docker run -p 8001:8001 kuchiuyas-ai
```

### **Producción**
```bash
# Con gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app

# Con systemd
sudo systemctl start kuchiuyas-ai
sudo systemctl enable kuchiuyas-ai
```

## 🔒 Seguridad

- **API Keys**: Autenticación requerida para endpoints
- **Rate Limiting**: Límites de uso por usuario
- **Validación**: Validación estricta de entradas
- **Logs**: Auditoría completa de todas las operaciones

## 📈 Rendimiento

- **Modelos**: Carga lazy de modelos de IA
- **Cache**: Sistema de cache inteligente
- **Async**: Procesamiento asíncrono completo
- **Escalabilidad**: Arquitectura preparada para escalar

## 🤝 Contribución

### **Flujo de Desarrollo**
1. Fork del repositorio
2. Crear rama feature: `git checkout -b feature/nueva-funcionalidad`
3. Commit cambios: `git commit -m 'Agregar nueva funcionalidad'`
4. Push a la rama: `git push origin feature/nueva-funcionalidad`
5. Crear Pull Request

### **Estándares de Código**
- **Python**: PEP 8, type hints, docstrings
- **Tests**: Cobertura mínima del 80%
- **Documentación**: README actualizado
- **Commits**: Mensajes descriptivos en español

## 📚 Documentación Adicional

- [API Reference](docs/api.md)
- [Modelos de IA](docs/models.md)
- [Integraciones](docs/integrations.md)
- [Troubleshooting](docs/troubleshooting.md)

## 🆘 Soporte

### **Problemas Comunes**
1. **Modelos no cargan**: Verificar espacio en disco y permisos
2. **Errores de memoria**: Ajustar configuración de modelos
3. **Problemas de red**: Verificar conectividad a APIs externas

### **Contacto**
- **Issues**: [GitHub Issues](https://github.com/panacea-icono/kuchiuyas/issues)
- **Discord**: [Servidor Kuchiuya](https://discord.gg/kuchiuyas)
- **Email**: soporte@panacea-icono.com

## 📄 Licencia

Este proyecto está bajo la licencia MIT. Ver [LICENSE](LICENSE) para más detalles.

## 🙏 Agradecimientos

- **Dr. Agapito Vélez Ovando** - Filosofía libertaria y visión
- **Kuchiuya Flow** - Sistema base de IA
- **Panacea Icono S.A.** - Integración y desarrollo
- **Comunidad Kuchiuya** - Testing y feedback

---

**🐷 ¡Que la libertad del cerdo que piensa ilumine tu código! 🚀**

> "El Estado teme al cerdo que piensa. El banquero odia al hocico que ríe. 
> Y el algoritmo se quiebra ante el albur sincero."
> - Dr. Agapito Vélez Ovando
