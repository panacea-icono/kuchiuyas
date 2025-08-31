#!/usr/bin/env python3
"""
Configuración de Inteligencia Artificial - kuchiuyasM
Configuraciones para modelos y procesamiento de AI
"""

import os
from typing import Dict, Any

# Configuración por defecto
DEFAULT_AI_CONFIG = {
    'models': {
        'nlp': {
            'enabled': True,
            'model_path': 'models/nlp/',
            'max_length': 512,
            'temperature': 0.7
        },
        'vision': {
            'enabled': True,
            'model_path': 'models/vision/',
            'confidence_threshold': 0.8,
            'max_objects': 10
        },
        'audio': {
            'enabled': False,
            'model_path': 'models/audio/',
            'sample_rate': 16000
        }
    },
    'memory': {
        'max_items': 1000,
        'ttl_hours': 24,
        'persistence': True
    },
    'processing': {
        'batch_size': 32,
        'timeout_seconds': 30,
        'retry_attempts': 3
    },
    'logging': {
        'level': 'INFO',
        'file': 'logs/ai_processor.log',
        'max_size_mb': 100
    }
}

def load_ai_config(config_path: str | None = None) -> Dict[str, Any]:
    """Cargar configuración de AI desde archivo o usar valores por defecto"""
    config = DEFAULT_AI_CONFIG.copy()
    
    if config_path and os.path.exists(config_path):
        try:
            # Intentar importar yaml si está disponible
            try:
                import yaml
                with open(config_path, 'r') as f:
                    file_config = yaml.safe_load(f)
                    # Merge configuración del archivo con valores por defecto
                    config.update(file_config)
            except ImportError:
                print("PyYAML no está instalado, usando configuración por defecto")
        except Exception as e:
            print(f"Error cargando configuración: {e}")
    
    return config

def get_model_config(config: Dict[str, Any], model_name: str) -> Dict[str, Any]:
    """Obtener configuración específica de un modelo"""
    return config.get('models', {}).get(model_name, {})

def validate_config(config: Dict[str, Any]) -> bool:
    """Validar configuración de AI"""
    required_keys = ['models', 'memory', 'processing']
    
    for key in required_keys:
        if key not in config:
            print(f"Error: Clave requerida '{key}' no encontrada en configuración")
            return False
    
    return True

# Configuración de ejemplo para desarrollo
DEV_CONFIG = {
    'models': {
        'nlp': {
            'enabled': True,
            'model_path': 'models/dev/nlp/',
            'max_length': 256,
            'temperature': 0.9
        }
    },
    'memory': {
        'max_items': 100,
        'ttl_hours': 1,
        'persistence': False
    }
}
