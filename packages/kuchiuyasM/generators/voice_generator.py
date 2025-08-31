"""
🐷 KUCHIUYA FLOW - Generador de Voz
Genera voz sintética usando ElevenLabs o Bark
"""

import os
import requests  # type: ignore
from typing import Dict, Any, Optional
from pathlib import Path
import subprocess

def generar_voz(guion: str, config: Dict[str, Any]) -> Optional[str]:
    """
    Generar voz sintética desde el guion
    
    Args:
        guion: Texto del guion
        config: Configuración del sistema
        
    Returns:
        Path del archivo de audio generado
    """
    try:
        # Limpiar guion para TTS
        texto_limpio = limpiar_texto_para_tts(guion)
        
        # Intentar ElevenLabs primero
        audio_path = generar_voz_elevenlabs(texto_limpio, config)
        
        if not audio_path:
            # Fallback a Bark si falla ElevenLabs
            audio_path = generar_voz_bark(texto_limpio, config)
        
        if not audio_path:
            # Fallback a TTS local si falla todo
            audio_path = generar_voz_local(texto_limpio, config)
        
        return audio_path
        
    except Exception as e:
        print(f"❌ Error generando voz: {e}")
        return generar_silencio(config)

def generar_voz_elevenlabs(texto: str, config: Dict[str, Any]) -> Optional[str]:
    """
    Generar voz usando ElevenLabs API
    
    Args:
        texto: Texto a convertir
        config: Configuración del sistema
        
    Returns:
        Path del archivo de audio o None si falla
    """
    try:
        import elevenlabs  # type: ignore
        
        # Configurar ElevenLabs
        elevenlabs.set_api_key(config['elevenlabs']['api_key'])
        
        print("🔊 Generando voz con ElevenLabs...")
        
        # Generar audio
        audio = elevenlabs.generate(
            text=texto,
            voice=config['elevenlabs']['voice_id'],
            model=config['elevenlabs']['model'],
            voice_settings=elevenlabs.VoiceSettings(
                stability=config['elevenlabs']['stability'],
                similarity_boost=config['elevenlabs']['similarity_boost']
            )
        )
        
        # Guardar audio
        output_path = config['paths']['outputs'] / "audio_kuchiuya.mp3"
        with open(output_path, 'wb') as f:
            f.write(audio)
        
        print(f"✅ Voz generada con ElevenLabs: {output_path}")
        return str(output_path)
        
    except Exception as e:
        print(f"❌ Error con ElevenLabs: {e}")
        return None

def generar_voz_bark(texto: str, config: Dict[str, Any]) -> Optional[str]:
    """
    Generar voz usando Bark (local)
    
    Args:
        texto: Texto a convertir
        config: Configuración del sistema
        
    Returns:
        Path del archivo de audio o None si falla
    """
    try:
        from bark import SAMPLE_RATE, generate_audio, preload_models
        from scipy.io.wavfile import write as write_wav
        
        print("🔊 Generando voz con Bark...")
        
        # Precargar modelos
        preload_models()
        
        # Generar audio
        audio_array = generate_audio(
            texto,
            history_prompt="v2/es_speaker_6",  # Voz en español
            text_temp=0.7,
            waveform_temp=0.7
        )
        
        # Guardar audio
        output_path = config['paths']['outputs'] / "audio_kuchiuya_bark.wav"
        write_wav(output_path, SAMPLE_RATE, audio_array)
        
        print(f"✅ Voz generada con Bark: {output_path}")
        return str(output_path)
        
    except Exception as e:
        print(f"❌ Error con Bark: {e}")
        return None

def generar_voz_local(texto: str, config: Dict[str, Any]) -> Optional[str]:
    """
    Generar voz usando TTS local (say en macOS, espeak en Linux)
    
    Args:
        texto: Texto a convertir
        config: Configuración del sistema
        
    Returns:
        Path del archivo de audio o None si falla
    """
    try:
        output_path = config['paths']['outputs'] / "audio_kuchiuya_local.wav"
        
        # Detectar sistema operativo
        import platform
        sistema = platform.system()
        
        if sistema == "Darwin":  # macOS
            # Usar 'say' de macOS
            cmd = [
                'say',
                '-v', 'Diego',  # Voz en español
                '-o', str(output_path),
                texto
            ]
        elif sistema == "Linux":
            # Usar espeak
            cmd = [
                'espeak',
                '-v', 'es',
                '-s', '150',  # Velocidad
                '-w', str(output_path),
                texto
            ]
        else:
            print("❌ Sistema no soportado para TTS local")
            return None
        
        # Ejecutar comando
        subprocess.run(cmd, check=True)
        
        print(f"✅ Voz generada localmente: {output_path}")
        return str(output_path)
        
    except Exception as e:
        print(f"❌ Error con TTS local: {e}")
        return None

def limpiar_texto_para_tts(guion: str) -> str:
    """
    Limpiar texto del guion para TTS
    
    Args:
        guion: Guion original
        
    Returns:
        Texto limpio para TTS
    """
    import re
    
    # Remover metadatos del guion
    texto = re.sub(r'\[.*?\]', '', guion)  # Remover [INTRO], [DESARROLLO], etc.
    texto = re.sub(r'#\w+', '', texto)     # Remover hashtags
    texto = re.sub(r'🐷|🎬|🤖|🌐|🎨|📱|🚀', '', texto)  # Remover emojis
    texto = re.sub(r'\n+', ' ', texto)     # Reemplazar saltos de línea
    texto = re.sub(r'\s+', ' ', texto)     # Limpiar espacios múltiples
    
    # Limpiar caracteres especiales
    texto = texto.replace('*', '')
    texto = texto.replace('_', '')
    texto = texto.replace('`', '')
    
    return texto.strip()

def generar_silencio(config: Dict[str, Any]) -> str:
    """
    Generar archivo de silencio como fallback
    
    Args:
        config: Configuración del sistema
        
    Returns:
        Path del archivo de silencio
    """
    try:
        import numpy as np
        from scipy.io.wavfile import write as write_wav
        
        # Generar 30 segundos de silencio
        duracion = 30  # segundos
        sample_rate = config['generation']['audio_sample_rate']
        silencio = np.zeros(int(sample_rate * duracion))
        
        # Guardar
        output_path = config['paths']['outputs'] / "silencio.wav"
        write_wav(output_path, sample_rate, silencio.astype(np.int16))
        
        print(f"⚠️ Archivo de silencio generado: {output_path}")
        return str(output_path)
        
    except Exception as e:
        print(f"❌ Error generando silencio: {e}")
        return ""

def convertir_audio_para_video(audio_path: str, config: Dict[str, Any]) -> str:
    """
    Convertir audio al formato correcto para video
    
    Args:
        audio_path: Path del audio original
        config: Configuración del sistema
        
    Returns:
        Path del audio convertido
    """
    try:
        import ffmpeg
        
        # Path de salida
        output_path = str(config['paths']['outputs'] / "audio_converted.wav")
        
        # Convertir con ffmpeg
        (
            ffmpeg
            .input(audio_path)
            .output(
                output_path,
                acodec='pcm_s16le',
                ar=config['generation']['audio_sample_rate'],
                ac=1  # Mono
            )
            .overwrite_output()
            .run(quiet=True)
        )
        
        print(f"✅ Audio convertido: {output_path}")
        return output_path
        
    except Exception as e:
        print(f"❌ Error convirtiendo audio: {e}")
        return audio_path

def ajustar_duracion_audio(audio_path: str, duracion_objetivo: float, config: Dict[str, Any]) -> str:
    """
    Ajustar duración del audio para que coincida con el video
    
    Args:
        audio_path: Path del audio original
        duracion_objetivo: Duración objetivo en segundos
        config: Configuración del sistema
        
    Returns:
        Path del audio ajustado
    """
    try:
        import ffmpeg
        
        # Path de salida
        output_path = str(config['paths']['outputs'] / "audio_adjusted.wav")
        
        # Ajustar duración con ffmpeg
        (
            ffmpeg
            .input(audio_path)
            .filter('atempo', duracion_objetivo / get_audio_duration(audio_path))
            .output(output_path)
            .overwrite_output()
            .run(quiet=True)
        )
        
        print(f"✅ Audio ajustado a {duracion_objetivo}s: {output_path}")
        return output_path
        
    except Exception as e:
        print(f"❌ Error ajustando duración: {e}")
        return audio_path

def get_audio_duration(audio_path: str) -> float:
    """
    Obtener duración del audio en segundos
    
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
