"""
🐷 KUCHIUYA FLOW - Generador de Contenido IA Satírico
Sistema modular para crear contenido audiovisual con IA
"""

from .text_generator import generar_guion
from .image_generator import generar_imagenes
from .voice_generator import generar_voz
from .video_builder import construir_video
from .config import load_config, validate_config

# Nuevos módulos para NFTs en Algorand
try:
    from .nft_generator import NFTGenerator
    from .algorand_client import AlgorandClient
    from .metadata_builder import MetadataBuilder
except ImportError:
    # Los módulos de NFT pueden no estar disponibles en todas las instalaciones
    pass

__version__ = "1.0.0"
__author__ = "Dr. Ignacio Tapia Vargas"
__email__ = "drtapiavargas@gmail.com"

__all__ = [
    'generar_guion',
    'generar_imagenes', 
    'generar_voz',
    'construir_video',
    'load_config',
    'validate_config',
    'NFTGenerator',
    'AlgorandClient', 
    'MetadataBuilder'
]
