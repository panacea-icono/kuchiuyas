"""
🐷 KUCHIUYA FLOW - Configuración del Sistema
Configuración centralizada para todas las APIs y servicios
"""

import os
from pathlib import Path
from typing import Dict, Any
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

def load_config() -> Dict[str, Any]:
    """
    Cargar configuración del sistema desde variables de entorno
    
    Returns:
        Dict con la configuración del sistema
        
    Raises:
        ValueError: Si faltan variables de entorno requeridas
    """
    # Verificar variables requeridas
    required_vars = ['OPENAI_API_KEY']
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    
    if missing_vars:
        raise ValueError(f"Variables de entorno faltantes: {', '.join(missing_vars)}")
    
    config = {
        # APIs principales
        'openai': {
            'api_key': os.getenv('OPENAI_API_KEY'),
            'model': os.getenv('DEFAULT_MODEL', 'gpt-4o'),
            'max_tokens': int(os.getenv('MAX_TOKENS', '2000')),
            'temperature': float(os.getenv('TEMPERATURE', '0.8'))
        },
        
        'elevenlabs': {
            'api_key': os.getenv('ELEVENLABS_API_KEY'),
            'voice_id': os.getenv('DEFAULT_VOICE_ID', 'pNInz6obpgDQGcFmaJgB'),
            'model': os.getenv('ELEVENLABS_MODEL', 'eleven_multilingual_v2'),
            'stability': float(os.getenv('VOICE_STABILITY', '0.5')),
            'similarity_boost': float(os.getenv('VOICE_SIMILARITY', '0.8'))
        },
        
        'huggingface': {
            'token': os.getenv('HUGGINGFACE_TOKEN'),
            'model_id': os.getenv('HF_MODEL_ID', 'stabilityai/stable-diffusion-xl-base-1.0'),
            'cache_dir': os.getenv('HF_CACHE_DIR', './cache')
        },
        
        # Configuración de generación
        'generation': {
            'image_size': (int(os.getenv('IMAGE_WIDTH', '1024')), int(os.getenv('IMAGE_HEIGHT', '1024'))),
            'num_inference_steps': int(os.getenv('INFERENCE_STEPS', '30')),
            'guidance_scale': float(os.getenv('GUIDANCE_SCALE', '7.5')),
            'video_fps': int(os.getenv('VIDEO_FPS', '24')),
            'audio_sample_rate': int(os.getenv('AUDIO_SAMPLE_RATE', '22050'))
        },
        
        # Directorios del proyecto
        'paths': {
            'data': Path(os.getenv('DATA_DIR', './data')),
            'outputs': Path(os.getenv('OUTPUT_DIR', './data/outputs')),
            'assets': Path(os.getenv('ASSETS_DIR', './data/assets')),
            'prompts': Path(os.getenv('PROMPTS_DIR', './data/prompts')),
            'cache': Path(os.getenv('CACHE_DIR', './cache'))
        },
        
        # Configuración de personalidad Kuchiuya
        'personality': {
            'tone': os.getenv('KUCHIUYA_TONE', 'satirico_libertario'),
            'style': os.getenv('KUCHIUYA_STYLE', 'irreverente_politico'),
            'language': os.getenv('KUCHIUYA_LANGUAGE', 'es'),
            'censorship_level': os.getenv('CENSORSHIP_LEVEL', 'none')
        }
    }
    
    # Crear directorios si no existen
    for path in config['paths'].values():
        path.mkdir(parents=True, exist_ok=True)
    
    return config

def validate_config(config: Dict[str, Any]) -> bool:
    """
    Validar que la configuración tiene las claves necesarias
    
    Args:
        config: Diccionario de configuración
        
    Returns:
        True si la configuración es válida, False otherwise
    """
    required_keys = [
        'openai.api_key',
        'elevenlabs.api_key',
        'huggingface.token'
    ]
    
    for key in required_keys:
        keys = key.split('.')
        value = config
        
        for k in keys:
            if k not in value or not value[k]:
                print(f"❌ Falta configuración: {key}")
                return False
            value = value[k]
    
    return True

# Prompts base para la personalidad Kuchiuya
KUCHIUYA_PROMPTS = {
    'base_personality': """
    Eres un Kuchiuya, una raza humano-porcina satírica que representa la rebelión contra el sistema.
    Tu personalidad es irreverente, políticamente incorrecta, libertaria y siempre con mordida.
    Usas humor ácido, referencias a la blockchain, criptomonedas y descentralización.
    Siempre terminas con algún "oink" o referencia porcina.
    """,
    
    'video_script': """
    Crea un guion satírico sobre: {tema}
    
    Estructura:
    1. Hook inicial (15 segundos)
    2. Desarrollo del tema con humor ácido (45 segundos)
    3. Conclusión libertaria con call to action (15 segundos)
    
    Estilo: Irreverente, políticamente incorrecto, pro-descentralización
    Duración: 75 segundos máximo
    Incluye: Referencias porcinas, crítica al sistema, humor negro
    """,
    
    'image_prompt': """
    Crea una imagen satírica que represente: {descripcion}
    
    Estilo: Cartoon político, colores vibrantes, estética meme
    Elementos: Cerdos humanizados, símbolos libertarios, crítica visual
    Calidad: Alta resolución, composición impactante
    """,
    
    'conversation': """
    Responde como un Kuchiuya satírico y libertario.
    Tema: {mensaje}
    
    Mantén el tono irreverente pero informativo.
    Incluye críticas al sistema cuando sea relevante.
    Usa humor inteligente y referencias actuales.
    Termina con algún "oink" creativo.
    """
}
