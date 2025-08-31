#!/usr/bin/env python3
"""
🐷 DEMOSTRACIÓN DEL SISTEMA DE IA KUCHIUYASM
Script de demostración que muestra todas las capacidades del sistema integrado

Uso: python demo_ai_system.py [--text] [--image] [--voice] [--video] [--all]
"""

import asyncio
import sys
import argparse
from pathlib import Path

# Agregar el directorio src al path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from kuchiuya_ai_system import create_kuchiuya_ai_system

async def demo_text_generation(ai_system):
    """Demostrar generación de texto"""
    print("\n📝 DEMOSTRACIÓN: Generación de Texto")
    print("=" * 50)
    
    prompt = "Explica la filosofía libertaria del Dr. Agapito Vélez Ovando"
    
    try:
        text = await ai_system.generate_text(prompt, style="libertario_picaro")
        print(f"🎯 Prompt: {prompt}")
        print(f"📄 Texto generado:\n{text}")
        return True
    except Exception as e:
        print(f"❌ Error generando texto: {e}")
        return False

async def demo_image_generation(ai_system):
    """Demostrar generación de imágenes"""
    print("\n🎨 DEMOSTRACIÓN: Generación de Imágenes")
    print("=" * 50)
    
    prompt = "Un cerdo libertario con sombrero de revolucionario, estilo artístico"
    
    try:
        image_path = await ai_system.generate_image(prompt, style="libertario")
        print(f"🎯 Prompt: {prompt}")
        print(f"🖼️  Imagen generada: {image_path}")
        return True
    except Exception as e:
        print(f"❌ Error generando imagen: {e}")
        return False

async def demo_voice_generation(ai_system):
    """Demostrar generación de voz"""
    print("\n🔊 DEMOSTRACIÓN: Generación de Voz")
    print("=" * 50)
    
    text = "¡Oink oink! Los Porsuinus han triunfado en la revolución libertaria!"
    
    try:
        voice_path = await ai_system.generate_voice(text, voice_id="kuchiuya-voice")
        print(f"📄 Texto: {text}")
        print(f"🎵 Voz generada: {voice_path}")
        return True
    except Exception as e:
        print(f"❌ Error generando voz: {e}")
        return False

async def demo_video_generation(ai_system):
    """Demostrar generación de video"""
    print("\n🎬 DEMOSTRACIÓN: Generación de Video")
    print("=" * 50)
    
    script = "Un corto documental sobre la revolución de los Porsuinus"
    images = ["imagen1.png", "imagen2.png", "imagen3.png"]
    audio = "audio_narracion.mp3"
    
    try:
        video_path = await ai_system.generate_video(script, images, audio)
        print(f"📝 Script: {script}")
        print(f"🖼️  Imágenes: {len(images)} imágenes")
        print(f"🎵 Audio: {audio}")
        print(f"🎬 Video generado: {video_path}")
        return True
    except Exception as e:
        print(f"❌ Error generando video: {e}")
        return False

async def demo_system_status(ai_system):
    """Demostrar estado del sistema"""
    print("\n🔧 DEMOSTRACIÓN: Estado del Sistema")
    print("=" * 50)
    
    try:
        status = await ai_system.get_system_status()
        
        print("📊 Estado del Sistema:")
        print(f"  🏷️  Nombre: {status['system']['name']}")
        print(f"  📦 Versión: {status['system']['version']}")
        print(f"  🚀 Inicializado: {status['system']['initialized']}")
        
        print(f"\n🧠 Modelos: {status['models']['loaded']} cargados")
        for name, model_status in status['models']['status'].items():
            print(f"  - {name}: {model_status}")
        
        print(f"\n🎨 Generadores: {status['generators']['available']} disponibles")
        for generator in status['generators']['list']:
            print(f"  - {generator}")
        
        print(f"\n🔗 Integraciones: {status['integrations']['enabled']} habilitadas")
        for integration in status['integrations']['list']:
            print(f"  - {integration}")
        
        print(f"\n🧠 Memoria: {'Cargada' if status['memory']['loaded'] else 'No cargada'}")
        if status['memory']['loaded']:
            print(f"  📏 Tamaño: {status['memory']['size']} caracteres")
        
        return True
    except Exception as e:
        print(f"❌ Error obteniendo estado: {e}")
        return False

async def demo_memory_context(ai_system):
    """Demostrar memoria contextual"""
    print("\n🧠 DEMOSTRACIÓN: Memoria Contextual")
    print("=" * 50)
    
    try:
        if ai_system.memory:
            context = ai_system.memory.get('context', '')
            loaded_at = ai_system.memory.get('loaded_at', '')
            size = ai_system.memory.get('size', 0)
            
            print(f"📅 Cargada: {loaded_at}")
            print(f"📏 Tamaño: {size} caracteres")
            print(f"📄 Contenido:\n{context[:200]}...")
            
            if size > 200:
                print(f"\n... y {size - 200} caracteres más")
        else:
            print("❌ No hay memoria contextual cargada")
        
        return True
    except Exception as e:
        print(f"❌ Error accediendo a memoria: {e}")
        return False

async def main():
    """Función principal de demostración"""
    parser = argparse.ArgumentParser(
        description='🐷 Demostración del Sistema de IA Kuchiuya',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python demo_ai_system.py --all          # Ejecutar todas las demostraciones
  python demo_ai_system.py --text         # Solo generación de texto
  python demo_ai_system.py --image --voice # Solo imagen y voz
        """
    )
    
    parser.add_argument('--text', action='store_true', help='Demostrar generación de texto')
    parser.add_argument('--image', action='store_true', help='Demostrar generación de imágenes')
    parser.add_argument('--voice', action='store_true', help='Demostrar generación de voz')
    parser.add_argument('--video', action='store_true', help='Demostrar generación de video')
    parser.add_argument('--status', action='store_true', help='Mostrar estado del sistema')
    parser.add_argument('--memory', action='store_true', help='Mostrar memoria contextual')
    parser.add_argument('--all', action='store_true', help='Ejecutar todas las demostraciones')
    
    args = parser.parse_args()
    
    # Si no se especifican argumentos, mostrar ayuda
    if not any(vars(args).values()):
        parser.print_help()
        return
    
    print("🐷 KUCHIUYA AI SYSTEM - DEMOSTRACIÓN COMPLETA")
    print("=" * 60)
    print("🧠 Sistema de Inteligencia Artificial Integrado")
    print("🎨 Generación Multimedia Completa")
    print("🔗 Integraciones Avanzadas")
    print("=" * 60)
    
    try:
        # Inicializar sistema de IA
        print("🚀 Inicializando sistema de IA Kuchiuya...")
        ai_system = await create_kuchiuya_ai_system()
        print("✅ Sistema inicializado exitosamente")
        
        # Ejecutar demostraciones solicitadas
        demos = []
        
        if args.all or args.text:
            demos.append(("Generación de Texto", demo_text_generation))
        
        if args.all or args.image:
            demos.append(("Generación de Imágenes", demo_image_generation))
        
        if args.all or args.voice:
            demos.append(("Generación de Voz", demo_voice_generation))
        
        if args.all or args.video:
            demos.append(("Generación de Video", demo_video_generation))
        
        if args.all or args.status:
            demos.append(("Estado del Sistema", demo_system_status))
        
        if args.all or args.memory:
            demos.append(("Memoria Contextual", demo_memory_context))
        
        # Ejecutar demostraciones
        results = []
        for demo_name, demo_func in demos:
            print(f"\n🎯 Ejecutando: {demo_name}")
            try:
                success = await demo_func(ai_system)
                results.append((demo_name, success))
            except Exception as e:
                print(f"❌ Error en {demo_name}: {e}")
                results.append((demo_name, False))
        
        # Mostrar resumen
        print("\n📊 RESUMEN DE DEMOSTRACIONES")
        print("=" * 40)
        
        successful = sum(1 for _, success in results if success)
        total = len(results)
        
        for demo_name, success in results:
            status = "✅ EXITOSA" if success else "❌ FALLIDA"
            print(f"  {demo_name}: {status}")
        
        print(f"\n🎯 Resultado: {successful}/{total} demostraciones exitosas")
        
        if successful == total:
            print("🎉 ¡Todas las demostraciones fueron exitosas!")
        else:
            print("⚠️  Algunas demostraciones fallaron. Revisa los logs para más detalles.")
        
        # Limpiar sistema
        await ai_system.cleanup()
        print("\n🧹 Sistema limpiado")
        
    except Exception as e:
        print(f"❌ Error fatal: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
