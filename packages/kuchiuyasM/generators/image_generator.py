"""
🐷 KUCHIUYA FLOW - Generador de Imágenes
Genera imágenes satíricas usando Stable Diffusion SDXL
"""

from PIL import Image
from typing import Dict, Any, List
import torch
from diffusers import StableDiffusionXLPipeline
from .config import KUCHIUYA_PROMPTS

def generar_imagenes(guion: str, config: Dict[str, Any]) -> List[str]:
    """
    Generar imágenes basadas en el guion usando SDXL
    
    Args:
        guion: Guion del video
        config: Configuración del sistema
        
    Returns:
        Lista de paths de imágenes generadas
    """
    try:
        from .text_generator import extraer_escenas_del_guion
        
        # Extraer escenas del guion
        escenas = extraer_escenas_del_guion(guion)
        
        # Generar imágenes para cada escena
        imagenes = []
        
        for i, escena in enumerate(escenas):
            print(f"🎨 Generando imagen {i+1}/{len(escenas)}: {escena[:50]}...")
            
            imagen_path = generar_imagen_sdxl(escena, i, config)
            if imagen_path:
                imagenes.append(imagen_path)
        
        return imagenes
        
    except Exception as e:
        print(f"❌ Error generando imágenes: {e}")
        return generar_imagenes_fallback(config)

def generar_imagen_sdxl(descripcion: str, index: int, config: Dict[str, Any]) -> str:
    """
    Generar una imagen individual usando SDXL
    
    Args:
        descripcion: Descripción de la imagen
        index: Índice de la imagen
        config: Configuración del sistema
        
    Returns:
        Path de la imagen generada
    """
    try:
        # Configurar pipeline SDXL
        pipe = StableDiffusionXLPipeline.from_pretrained(
            config['huggingface']['model_id'],
            torch_dtype=torch.float16,
            use_auth_token=config['huggingface']['token'],
            cache_dir=config['paths']['cache']
        )
        
        if torch.cuda.is_available():
            pipe = pipe.to("cuda")
        
        # Construir prompt mejorado
        prompt = KUCHIUYA_PROMPTS['image_prompt'].format(descripcion=descripcion)
        
        # Prompt negativo para mejor calidad
        negative_prompt = """
        blurry, low quality, distorted, ugly, bad anatomy, 
        extra limbs, poorly drawn, out of frame, mutation,
        text, watermark, signature, logo
        """
        
        # Generar imagen
        image = pipe(
            prompt=prompt,
            negative_prompt=negative_prompt,
            width=config['generation']['image_size'][0],
            height=config['generation']['image_size'][1],
            num_inference_steps=config['generation']['num_inference_steps'],
            guidance_scale=config['generation']['guidance_scale']
        ).images[0]
        
        # Guardar imagen
        output_path = config['paths']['outputs'] / f"imagen_{index:03d}.png"
        image.save(output_path)
        
        print(f"✅ Imagen generada: {output_path}")
        return str(output_path)
        
    except Exception as e:
        print(f"❌ Error generando imagen SDXL: {e}")
        return generar_imagen_placeholder(index, config)

def generar_imagen_placeholder(index: int, config: Dict[str, Any]) -> str:
    """
    Generar imagen placeholder si falla SDXL
    
    Args:
        index: Índice de la imagen
        config: Configuración del sistema
        
    Returns:
        Path de la imagen placeholder
    """
    try:
        # Crear imagen placeholder
        width, height = config['generation']['image_size']
        
        # Colores Kuchiuya
        colors = [
            (255, 182, 193),  # Rosa cerdo
            (255, 20, 147),   # Rosa fuerte
            (128, 0, 128),    # Morado
            (255, 69, 0),     # Rojo-naranja
            (255, 215, 0)     # Dorado
        ]
        
        color = colors[index % len(colors)]
        
        # Crear imagen sólida
        image = Image.new('RGB', (width, height), color)
        
        # Guardar
        output_path = config['paths']['outputs'] / f"placeholder_{index:03d}.png"
        image.save(output_path)
        
        print(f"⚠️ Imagen placeholder generada: {output_path}")
        return str(output_path)
        
    except Exception as e:
        print(f"❌ Error generando placeholder: {e}")
        return ""

def generar_imagenes_fallback(config: Dict[str, Any]) -> List[str]:
    """
    Generar imágenes básicas si falla el sistema principal
    
    Args:
        config: Configuración del sistema
        
    Returns:
        Lista de paths de imágenes placeholder
    """
    imagenes = []
    
    for i in range(3):  # 3 imágenes básicas
        imagen_path = generar_imagen_placeholder(i, config)
        if imagen_path:
            imagenes.append(imagen_path)
    
    return imagenes

def generar_imagen_civitai(prompt: str, config: Dict[str, Any]) -> str:
    """
    Generar imagen usando API de Civitai (implementación futura)
    
    Args:
        prompt: Prompt para la imagen
        config: Configuración del sistema
        
    Returns:
        Path de la imagen generada
    """
    # TODO: Implementar integración con Civitai
    print("🚧 Integración con Civitai en desarrollo...")
    return generar_imagen_placeholder(0, config)

def generar_imagen_drawthings(prompt: str, config: Dict[str, Any]) -> str:
    """
    Generar imagen usando DrawThings local (implementación futura)
    
    Args:
        prompt: Prompt para la imagen
        config: Configuración del sistema
        
    Returns:
        Path de la imagen generada
    """
    # TODO: Implementar integración con DrawThings
    print("🚧 Integración con DrawThings en desarrollo...")
    return generar_imagen_placeholder(0, config)

def optimizar_imagen(image_path: str, config: Dict[str, Any]) -> str:
    """
    Optimizar imagen para video (resize, formato, etc.)
    
    Args:
        image_path: Path de la imagen original
        config: Configuración del sistema
        
    Returns:
        Path de la imagen optimizada
    """
    try:
        # Abrir imagen
        image = Image.open(image_path)
        
        # Redimensionar si es necesario
        target_size = config['generation']['image_size']
        if image.size != target_size:
            image = image.resize(target_size, Image.Resampling.LANCZOS)
        
        # Convertir a RGB si es necesario
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Guardar versión optimizada
        optimized_path = image_path.replace('.png', '_optimized.png')
        image.save(optimized_path, 'PNG', optimize=True)
        
        return optimized_path
        
    except Exception as e:
        print(f"❌ Error optimizando imagen: {e}")
        return image_path
