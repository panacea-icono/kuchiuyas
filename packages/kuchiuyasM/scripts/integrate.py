#!/usr/bin/env python3
"""
Script de Integración - kuchiuyasM
Integra el módulo de AI con el sistema principal
"""

import sys
import os
import logging
from pathlib import Path

# Agregar el directorio src al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from ai_processor import create_ai_processor
from config.ai_config import load_ai_config, validate_config

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

def main():
    """Función principal de integración"""
    print("🧠 Integrando módulo kuchiuyasM...")
    
    try:
        # Cargar configuración
        config = load_ai_config()
        
        # Validar configuración
        if not validate_config(config):
            print("❌ Error en la configuración")
            return 1
        
        # Crear procesador de AI
        ai_processor = create_ai_processor(config)
        
        # Inicializar modelos
        ai_processor.initialize_models()
        
        # Probar funcionalidad
        test_text = "Hola, este es un texto de prueba para kuchiuyasM"
        result = ai_processor.process_text(test_text)
        
        print("✅ Integración completada exitosamente")
        print(f"📊 Resultado de prueba: {result}")
        print(f"🔧 Estado del procesador: {ai_processor.get_status()}")
        
        return 0
        
    except Exception as e:
        logger.error(f"Error en la integración: {e}")
        print(f"❌ Error: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
