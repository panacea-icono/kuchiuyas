"""
🐷 KUCHIUYA FLOW - Constructor de Video
Ensambla imágenes, audio y efectos en video final usando ffmpeg
"""

import os
import subprocess
from typing import Dict, Any, List
from pathlib import Path
import json

def construir_video(imagenes: List[str], audio: str, output_path: str, config: Dict[str, Any]) -> str:
    """
    Construir video final combinando imágenes y audio
    
    Args:
        imagenes: Lista de paths de imágenes
        audio: Path del archivo de audio
        output_path: Path del video de salida
        config: Configuración del sistema
        
    Returns:
        Path del video generado
    """
    try:
        print("🎞️ Construyendo video final...")
        
        # Preparar archivos
        imagenes_preparadas = preparar_imagenes(imagenes, config)
        audio_preparado = preparar_audio(audio, config)
        
        # Crear video con ffmpeg
        video_path = crear_video_ffmpeg(imagenes_preparadas, audio_preparado, output_path, config)
        
        # Agregar efectos y transiciones
        video_final = agregar_efectos(video_path, config)
        
        # Comprimir para distribución
        video_comprimido = comprimir_video(video_final, config)
        
        print(f"✅ Video construido: {video_comprimido}")
        return video_comprimido
        
    except Exception as e:
        print(f"❌ Error construyendo video: {e}")
        return crear_video_simple(imagenes, audio, output_path, config)

def preparar_imagenes(imagenes: List[str], config: Dict[str, Any]) -> List[str]:
    """
    Preparar imágenes para video (redimensionar, optimizar)
    
    Args:
        imagenes: Lista de paths de imágenes
        config: Configuración del sistema
        
    Returns:
        Lista de paths de imágenes preparadas
    """
    try:
        from PIL import Image
        
        imagenes_preparadas = []
        target_size = config['generation']['image_size']
        
        for i, imagen_path in enumerate(imagenes):
            # Abrir imagen
            image = Image.open(imagen_path)
            
            # Redimensionar manteniendo aspecto
            image = image.resize(target_size, Image.Resampling.LANCZOS)
            
            # Convertir a RGB
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Guardar preparada
            prepared_path = config['paths']['outputs'] / f"prepared_{i:03d}.jpg"
            image.save(prepared_path, 'JPEG', quality=95)
            
            imagenes_preparadas.append(str(prepared_path))
        
        return imagenes_preparadas
        
    except Exception as e:
        print(f"❌ Error preparando imágenes: {e}")
        return imagenes

def preparar_audio(audio_path: str, config: Dict[str, Any]) -> str:
    """
    Preparar audio para video
    
    Args:
        audio_path: Path del audio original
        config: Configuración del sistema
        
    Returns:
        Path del audio preparado
    """
    try:
        from .voice_generator import convertir_audio_para_video
        
        # Convertir a formato compatible
        audio_convertido = convertir_audio_para_video(audio_path, config)
        
        return audio_convertido
        
    except Exception as e:
        print(f"❌ Error preparando audio: {e}")
        return audio_path

def crear_video_ffmpeg(imagenes: List[str], audio: str, output_path: str, config: Dict[str, Any]) -> str:
    """
    Crear video usando ffmpeg
    
    Args:
        imagenes: Lista de imágenes preparadas
        audio: Path del audio preparado
        output_path: Path de salida
        config: Configuración del sistema
        
    Returns:
        Path del video creado
    """
    try:
        import ffmpeg
        
        # Calcular duración por imagen
        duracion_total = get_audio_duration(audio)
        duracion_por_imagen = duracion_total / len(imagenes)
        
        # Crear lista de imágenes para ffmpeg
        imagen_inputs = []
        for i, imagen in enumerate(imagenes):
            imagen_inputs.append(
                ffmpeg.input(imagen, loop=1, t=duracion_por_imagen)
            )
        
        # Concatenar imágenes
        video_stream = ffmpeg.concat(*imagen_inputs, v=1, a=0)
        
        # Agregar audio
        audio_stream = ffmpeg.input(audio)
        
        # Combinar video y audio
        output = ffmpeg.output(
            video_stream, audio_stream,
            output_path,
            vcodec='libx264',
            acodec='aac',
            pix_fmt='yuv420p',
            r=config['generation']['video_fps'],
            shortest=None
        )
        
        # Ejecutar
        ffmpeg.run(output, overwrite_output=True, quiet=True)
        
        print(f"✅ Video creado con ffmpeg: {output_path}")
        return output_path
        
    except Exception as e:
        print(f"❌ Error con ffmpeg: {e}")
        return crear_video_simple_subprocess(imagenes, audio, output_path, config)

def crear_video_simple_subprocess(imagenes: List[str], audio: str, output_path: str, config: Dict[str, Any]) -> str:
    """
    Crear video usando subprocess con ffmpeg
    
    Args:
        imagenes: Lista de imágenes
        audio: Path del audio
        output_path: Path de salida
        config: Configuración del sistema
        
    Returns:
        Path del video creado
    """
    try:
        # Crear archivo de lista para ffmpeg
        lista_path = config['paths']['outputs'] / "image_list.txt"
        
        with open(lista_path, 'w') as f:
            for imagen in imagenes:
                f.write(f"file '{imagen}'\n")
                f.write(f"duration 5\n")  # 5 segundos por imagen
        
        # Comando ffmpeg
        cmd = [
            'ffmpeg',
            '-f', 'concat',
            '-safe', '0',
            '-i', str(lista_path),
            '-i', audio,
            '-c:v', 'libx264',
            '-c:a', 'aac',
            '-pix_fmt', 'yuv420p',
            '-r', str(config['generation']['video_fps']),
            '-shortest',
            '-y',  # Sobrescribir
            output_path
        ]
        
        # Ejecutar
        subprocess.run(cmd, check=True, capture_output=True)
        
        print(f"✅ Video creado con subprocess: {output_path}")
        return output_path
        
    except Exception as e:
        print(f"❌ Error con subprocess: {e}")
        return crear_video_moviepy(imagenes, audio, output_path, config)

def crear_video_moviepy(imagenes: List[str], audio: str, output_path: str, config: Dict[str, Any]) -> str:
    """
    Crear video usando MoviePy como fallback
    
    Args:
        imagenes: Lista de imágenes
        audio: Path del audio
        output_path: Path de salida
        config: Configuración del sistema
        
    Returns:
        Path del video creado
    """
    try:
        from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips
        
        # Crear clips de imagen
        clips = []
        duracion_por_imagen = 5  # 5 segundos por imagen
        
        for imagen in imagenes:
            clip = ImageClip(imagen, duration=duracion_por_imagen)
            clips.append(clip)
        
        # Concatenar clips
        video = concatenate_videoclips(clips, method="compose")
        
        # Agregar audio
        audio_clip = AudioFileClip(audio)
        video = video.set_audio(audio_clip)
        
        # Ajustar duración
        video = video.subclip(0, min(video.duration, audio_clip.duration))
        
        # Exportar
        video.write_videofile(
            output_path,
            fps=config['generation']['video_fps'],
            codec='libx264',
            audio_codec='aac'
        )
        
        print(f"✅ Video creado con MoviePy: {output_path}")
        return output_path
        
    except Exception as e:
        print(f"❌ Error con MoviePy: {e}")
        return output_path

def agregar_efectos(video_path: str, config: Dict[str, Any]) -> str:
    """
    Agregar efectos y transiciones al video
    
    Args:
        video_path: Path del video base
        config: Configuración del sistema
        
    Returns:
        Path del video con efectos
    """
    try:
        output_path = video_path.replace('.mp4', '_effects.mp4')
        
        # Efectos básicos con ffmpeg
        cmd = [
            'ffmpeg',
            '-i', video_path,
            '-vf', 'fade=in:0:30,fade=out:st=145:d=30',  # Fade in/out
            '-y',
            output_path
        ]
        
        subprocess.run(cmd, check=True, capture_output=True)
        
        print(f"✅ Efectos agregados: {output_path}")
        return output_path
        
    except Exception as e:
        print(f"❌ Error agregando efectos: {e}")
        return video_path

def comprimir_video(video_path: str, config: Dict[str, Any]) -> str:
    """
    Comprimir video para distribución
    
    Args:
        video_path: Path del video original
        config: Configuración del sistema
        
    Returns:
        Path del video comprimido
    """
    try:
        output_path = video_path.replace('.mp4', '_compressed.mp4')
        
        # Comprimir con ffmpeg
        cmd = [
            'ffmpeg',
            '-i', video_path,
            '-vcodec', 'libx264',
            '-crf', '23',  # Calidad (0-51, menor = mejor calidad)
            '-preset', 'medium',
            '-acodec', 'aac',
            '-b:a', '128k',
            '-y',
            output_path
        ]
        
        subprocess.run(cmd, check=True, capture_output=True)
        
        print(f"✅ Video comprimido: {output_path}")
        return output_path
        
    except Exception as e:
        print(f"❌ Error comprimiendo video: {e}")
        return video_path

def crear_video_simple(imagenes: List[str], audio: str, output_path: str, config: Dict[str, Any]) -> str:
    """
    Crear video simple como último recurso
    
    Args:
        imagenes: Lista de imágenes
        audio: Path del audio
        output_path: Path de salida
        config: Configuración del sistema
        
    Returns:
        Path del video creado
    """
    try:
        # Usar la primera imagen como video estático
        if imagenes:
            primera_imagen = imagenes[0]
        else:
            # Crear imagen placeholder
            from .image_generator import generar_imagen_placeholder
            primera_imagen = generar_imagen_placeholder(0, config)
        
        # Crear video estático con una imagen
        cmd = [
            'ffmpeg',
            '-loop', '1',
            '-i', primera_imagen,
            '-i', audio,
            '-c:v', 'libx264',
            '-c:a', 'aac',
            '-pix_fmt', 'yuv420p',
            '-shortest',
            '-y',
            output_path
        ]
        
        subprocess.run(cmd, check=True, capture_output=True)
        
        print(f"✅ Video simple creado: {output_path}")
        return output_path
        
    except Exception as e:
        print(f"❌ Error creando video simple: {e}")
        return output_path

def get_audio_duration(audio_path: str) -> float:
    """
    Obtener duración del audio
    
    Args:
        audio_path: Path del archivo de audio
        
    Returns:
        Duración en segundos
    """
    try:
        import ffmpeg
        
        probe = ffmpeg.probe(audio_path)
        return float(probe['streams'][0]['duration'])
        
    except Exception as e:
        print(f"❌ Error obteniendo duración: {e}")
        return 30.0  # Default 30 segundos

def crear_thumbnail(video_path: str, config: Dict[str, Any]) -> str:
    """
    Crear thumbnail del video
    
    Args:
        video_path: Path del video
        config: Configuración del sistema
        
    Returns:
        Path del thumbnail creado
    """
    try:
        thumbnail_path = str(config['paths']['outputs'] / "thumbnail.jpg")
        
        # Extraer frame del medio del video
        cmd = [
            'ffmpeg',
            '-i', video_path,
            '-ss', '00:00:05',  # Segundo 5
            '-vframes', '1',
            '-y',
            thumbnail_path
        ]
        
        subprocess.run(cmd, check=True, capture_output=True)
        
        print(f"✅ Thumbnail creado: {thumbnail_path}")
        return thumbnail_path
        
    except Exception as e:
        print(f"❌ Error creando thumbnail: {e}")
        return ""

def generar_metadata(video_path: str, config: Dict[str, Any]) -> Dict[str, Any]:
    """
    Generar metadata del video
    
    Args:
        video_path: Path del video
        config: Configuración del sistema
        
    Returns:
        Diccionario con metadata
    """
    try:
        import ffmpeg
        
        # Obtener información del video
        probe = ffmpeg.probe(video_path)
        video_info = probe['streams'][0]
        
        metadata = {
            'duracion': float(video_info.get('duration', 0)),
            'fps': eval(video_info.get('r_frame_rate', '24/1')),
            'resolucion': f"{video_info.get('width', 1024)}x{video_info.get('height', 1024)}",
            'codec': video_info.get('codec_name', 'unknown'),
            'tamaño_archivo': os.path.getsize(video_path),
            'generado_por': 'KUCHIUYA FLOW',
            'version': '1.0.0'
        }
        
        # Guardar metadata
        metadata_path = str(config['paths']['outputs'] / "metadata.json")
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)
        
        return metadata
        
    except Exception as e:
        print(f"❌ Error generando metadata: {e}")
        return {}
