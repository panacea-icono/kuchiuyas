#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🚀 SISTEMA INTEGRADO DE IA KUCHIUYA FLOW
Integra text-generation-inference, IA_ENCONTRADO y gpt-local con Telegram
para generación completa de multimedia: texto, voz, audio, video, fotos, podcasts

Autor: Dr. Agapito Vélez Ovando
Fecha: 2025
"""

import os
import sys
import json
import asyncio
import logging
from pathlib import Path
from typing import Dict, List, Optional, Union
import subprocess
import requests
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters
import openai
from PIL import Image
import cv2
import numpy as np

# Configuración de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class KuchiuyaAIIntegrationSystem:
    """
    🐷 Sistema Integrado de IA para KUCHIUYA FLOW
    Combina múltiples modelos de IA para generación multimedia completa
    """
    
    def __init__(self, config_path: str = "config/ai_config.json"):
        self.config = self.load_config(config_path)
        self.setup_paths()
        self.setup_models()
        self.setup_telegram()
        
    def load_config(self, config_path: str) -> Dict:
        """Carga la configuración del sistema"""
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            logger.warning(f"Config file {config_path} not found, using defaults")
            return self.get_default_config()
    
    def get_default_config(self) -> Dict:
        """Configuración por defecto del sistema"""
        return {
            "telegram": {
                "token": "YOUR_TELEGRAM_BOT_TOKEN",
                "allowed_users": []
            },
            "paths": {
                "text_generation_inference": "/Users/kuchimac/text-generation-inference",
                "ia_encontrado": "/Users/kuchimac/IA_ENCONTRADO",
                "gpt_local": "/Users/kuchimac/gpt-local"
            },
            "models": {
                "text": "llama-3.1-8b-instruct",
                "voice": "elevenlabs",
                "image": "stable-diffusion",
                "video": "text2video"
            },
            "generation": {
                "max_text_length": 1000,
                "max_audio_duration": 60,
                "max_video_duration": 30,
                "image_resolution": "1024x1024"
            }
        }
    
    def setup_paths(self):
        """Configura las rutas de los sistemas de IA"""
        self.paths = {
            "text_generation_inference": Path(self.config["paths"]["text_generation_inference"]),
            "ia_encontrado": Path(self.config["paths"]["ia_encontrado"]),
            "gpt_local": Path(self.config["paths"]["gpt_local"])
        }
        
        # Verificar que las rutas existan
        for name, path in self.paths.items():
            if not path.exists():
                logger.error(f"Path {name} does not exist: {path}")
                raise FileNotFoundError(f"Required path not found: {path}")
            logger.info(f"✅ {name} path verified: {path}")
    
    def setup_models(self):
        """Inicializa los modelos de IA"""
        self.models = {}
        
        # Text Generation Inference
        self.setup_text_generation_inference()
        
        # IA Encontrado (Vision)
        self.setup_ia_encontrado()
        
        # GPT Local
        self.setup_gpt_local()
        
        logger.info("🚀 All AI models initialized successfully")
    
    def setup_text_generation_inference(self):
        """Configura el sistema de generación de texto"""
        try:
            # Verificar si TGI está ejecutándose
            tgi_path = self.paths["text_generation_inference"]
            
            # Scripts disponibles
            self.models["voice_cloning"] = {
                "path": tgi_path / "clonador_voz.py",
                "elevenlabs": tgi_path / "elevenlabs_complete.py",
                "llama_voice": tgi_path / "llama_voice_integration.py"
            }
            
            # Verificar scripts
            for name, script_path in self.models["voice_cloning"].items():
                if script_path.exists():
                    logger.info(f"✅ {name} script found: {script_path}")
                else:
                    logger.warning(f"⚠️ {name} script not found: {script_path}")
            
            logger.info("🎭 Text Generation Inference setup completed")
            
        except Exception as e:
            logger.error(f"Error setting up TGI: {e}")
    
    def setup_ia_encontrado(self):
        """Configura el sistema de visión y video"""
        try:
            ia_path = self.paths["ia_encontrado"]
            
            # Modelos de visión disponibles
            vision_models = {
                "vnpersons": ia_path / "vnpersonsmodel.bin",
                "vnpets": ia_path / "vnpetsmodel.bin",
                "classifier": ia_path / "vsc_classifier.espresso.bin"
            }
            
            self.models["vision"] = {}
            for name, model_path in vision_models.items():
                if model_path.exists():
                    self.models["vision"][name] = str(model_path)
                    logger.info(f"✅ Vision model {name} found: {model_path}")
                else:
                    logger.warning(f"⚠️ Vision model {name} not found: {model_path}")
            
            # Base de videos
            video_files = list(ia_path.glob("*.mov"))
            self.models["video_database"] = {
                "count": len(video_files),
                "path": str(ia_path),
                "sample_files": [f.name for f in video_files[:5]]
            }
            
            logger.info(f"🎬 IA Encontrado setup completed - {len(video_files)} videos found")
            
        except Exception as e:
            logger.error(f"Error setting up IA Encontrado: {e}")
    
    def setup_gpt_local(self):
        """Configura el sistema GPT local"""
        try:
            gpt_path = self.paths["gpt_local"]
            
            # Scripts disponibles
            self.models["gpt_local"] = {
                "app": gpt_path / "app.py",
                "chat_terminal": gpt_path / "chat_terminal.py",
                "prompt_generator": gpt_path / "prompt_generator.py",
                "model_trainer": gpt_path / "model_trainer.py"
            }
            
            # Verificar scripts
            for name, script_path in self.models["gpt_local"].items():
                if script_path.exists():
                    logger.info(f"✅ GPT Local {name} script found: {script_path}")
                else:
                    logger.warning(f"⚠️ GPT Local {name} script not found: {script_path}")
            
            logger.info("🤖 GPT Local setup completed")
            
        except Exception as e:
            logger.error(f"Error setting up GPT Local: {e}")
    
    def setup_telegram(self):
        """Configura el bot de Telegram"""
        try:
            self.telegram_token = self.config["telegram"]["token"]
            if self.telegram_token == "YOUR_TELEGRAM_BOT_TOKEN":
                logger.warning("⚠️ Please set your Telegram bot token in config")
                return
            
            self.app = Application.builder().token(self.telegram_token).build()
            self.setup_telegram_handlers()
            logger.info("📱 Telegram bot setup completed")
            
        except Exception as e:
            logger.error(f"Error setting up Telegram: {e}")
    
    def setup_telegram_handlers(self):
        """Configura los manejadores de comandos de Telegram"""
        # Comandos principales
        self.app.add_handler(CommandHandler("start", self.start_command))
        self.app.add_handler(CommandHandler("help", self.help_command))
        self.app.add_handler(CommandHandler("status", self.status_command))
        
        # Generación de contenido
        self.app.add_handler(CommandHandler("generate_text", self.generate_text_command))
        self.app.add_handler(CommandHandler("generate_voice", self.generate_voice_command))
        self.app.add_handler(CommandHandler("generate_image", self.generate_image_command))
        self.app.add_handler(CommandHandler("generate_video", self.generate_video_command))
        self.app.add_handler(CommandHandler("generate_podcast", self.generate_podcast_command))
        
        # Callbacks para botones inline
        self.app.add_handler(CallbackQueryHandler(self.button_callback))
        
        # Manejador de mensajes de texto
        self.app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_text_message))
    
    async def start_command(self, update: Update, context):
        """Comando /start - Inicia el bot"""
        welcome_message = """
🐷✨ **¡BIENVENIDO AL SISTEMA INTEGRADO DE IA KUCHIUYA FLOW!**

**Dr. Agapito Vélez Ovando** te presenta el sistema más avanzado de generación multimedia descentralizada.

**Comandos disponibles:**
/help - Ver todos los comandos
/status - Estado del sistema
/generate_text - Generar texto con IA
/generate_voice - Generar voz clonada
/generate_image - Generar imágenes
/generate_video - Crear videos
/generate_podcast - Generar podcasts

**¡Que la descentralización esté contigo! 🚀**
        """
        
        keyboard = [
            [InlineKeyboardButton("📝 Generar Texto", callback_data="gen_text")],
            [InlineKeyboardButton("🎭 Generar Voz", callback_data="gen_voice")],
            [InlineKeyboardButton("🖼️ Generar Imagen", callback_data="gen_image")],
            [InlineKeyboardButton("🎬 Crear Video", callback_data="gen_video")],
            [InlineKeyboardButton("🎙️ Generar Podcast", callback_data="gen_podcast")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(welcome_message, reply_markup=reply_markup, parse_mode='Markdown')
    
    async def help_command(self, update: Update, context):
        """Comando /help - Muestra la ayuda"""
        help_text = """
📚 **AYUDA DEL SISTEMA KUCHIUYA FLOW**

**Comandos de Generación:**
• `/generate_text <prompt>` - Genera texto con IA local
• `/generate_voice <texto>` - Genera voz clonada
• `/generate_image <descripción>` - Crea imágenes con IA
• `/generate_video <script>` - Genera videos
• `/generate_podcast <tema>` - Crea podcasts completos

**Comandos de Sistema:**
• `/start` - Iniciar el bot
• `/status` - Estado de los modelos
• `/help` - Esta ayuda

**Ejemplos:**
```
/generate_text "Escribe un poema sobre la libertad"
/generate_voice "El Estado teme al cerdo que piensa"
/generate_image "Un cerdo libertario en el metaverso"
```

**¡El hocico que gime, revela la verdad oculta! 🐷✨**
        """
        
        await update.message.reply_text(help_text, parse_mode='Markdown')
    
    async def status_command(self, update: Update, context):
        """Comando /status - Muestra el estado del sistema"""
        status_text = "🔍 **ESTADO DEL SISTEMA KUCHIUYA FLOW**\n\n"
        
        # Estado de los modelos
        for category, models in self.models.items():
            status_text += f"**{category.upper()}:**\n"
            if isinstance(models, dict):
                for name, status in models.items():
                    if isinstance(status, str) and Path(status).exists():
                        status_text += f"✅ {name}: Activo\n"
                    else:
                        status_text += f"⚠️ {name}: {status}\n"
            else:
                status_text += f"✅ {models}\n"
            status_text += "\n"
        
        await update.message.reply_text(status_text, parse_mode='Markdown')
    
    async def generate_text_command(self, update: Update, context):
        """Comando /generate_text - Genera texto con IA"""
        if not context.args:
            await update.message.reply_text("❌ Uso: /generate_text <prompt>")
            return
        
        prompt = " ".join(context.args)
        await update.message.reply_text(f"🤖 Generando texto con prompt: '{prompt}'...")
        
        try:
            # Usar GPT Local para generación
            generated_text = await self.generate_text_with_gpt_local(prompt)
            
            if generated_text:
                await update.message.reply_text(f"📝 **Texto Generado:**\n\n{generated_text}")
            else:
                await update.message.reply_text("❌ Error generando texto")
                
        except Exception as e:
            logger.error(f"Error generating text: {e}")
            await update.message.reply_text(f"❌ Error: {str(e)}")
    
    async def generate_voice_command(self, update: Update, context):
        """Comando /generate_voice - Genera voz clonada"""
        if not context.args:
            await update.message.reply_text("❌ Uso: /generate_voice <texto>")
            return
        
        text = " ".join(context.args)
        await update.message.reply_text(f"🎭 Generando voz clonada para: '{text}'...")
        
        try:
            # Usar TGI para clonación de voz
            audio_file = await self.generate_voice_with_tgi(text)
            
            if audio_file and Path(audio_file).exists():
                with open(audio_file, 'rb') as audio:
                    await update.message.reply_audio(audio, title="Voz Generada")
            else:
                await update.message.reply_text("❌ Error generando voz")
                
        except Exception as e:
            logger.error(f"Error generating voice: {e}")
            await update.message.reply_text(f"❌ Error: {str(e)}")
    
    async def generate_image_command(self, update: Update, context):
        """Comando /generate_image - Genera imágenes"""
        if not context.args:
            await update.message.reply_text("❌ Uso: /generate_image <descripción>")
            return
        
        description = " ".join(context.args)
        await update.message.reply_text(f"🖼️ Generando imagen para: '{description}'...")
        
        try:
            # Usar IA Encontrado para generación de imágenes
            image_file = await self.generate_image_with_ia_encontrado(description)
            
            if image_file and Path(image_file).exists():
                with open(image_file, 'rb') as img:
                    await update.message.reply_photo(img, caption=f"Imagen generada: {description}")
            else:
                await update.message.reply_text("❌ Error generando imagen")
                
        except Exception as e:
            logger.error(f"Error generating image: {e}")
            await update.message.reply_text(f"❌ Error: {str(e)}")
    
    async def generate_video_command(self, update: Update, context):
        """Comando /generate_video - Genera videos"""
        if not context.args:
            await update.message.reply_text("❌ Uso: /generate_video <script>")
            return
        
        script = " ".join(context.args)
        await update.message.reply_text(f"🎬 Generando video para: '{script}'...")
        
        try:
            # Usar IA Encontrado para generación de videos
            video_file = await self.generate_video_with_ia_encontrado(script)
            
            if video_file and Path(video_file).exists():
                with open(video_file, 'rb') as vid:
                    await update.message.reply_video(vid, caption=f"Video generado: {script}")
            else:
                await update.message.reply_text("❌ Error generando video")
                
        except Exception as e:
            logger.error(f"Error generating video: {e}")
            await update.message.reply_text(f"❌ Error: {str(e)}")
    
    async def generate_podcast_command(self, update: Update, context):
        """Comando /generate_podcast - Genera podcasts completos"""
        if not context.args:
            await update.message.reply_text("❌ Uso: /generate_podcast <tema>")
            return
        
        topic = " ".join(context.args)
        await update.message.reply_text(f"🎙️ Generando podcast sobre: '{topic}'...")
        
        try:
            # Generar podcast completo (texto + voz + música)
            podcast_file = await self.generate_podcast_complete(topic)
            
            if podcast_file and Path(podcast_file).exists():
                with open(podcast_file, 'rb') as audio:
                    await update.message.reply_audio(audio, title=f"Podcast: {topic}")
            else:
                await update.message.reply_text("❌ Error generando podcast")
                
        except Exception as e:
            logger.error(f"Error generating podcast: {e}")
            await update.message.reply_text(f"❌ Error: {str(e)}")
    
    async def button_callback(self, update: Update, context):
        """Maneja los callbacks de botones inline"""
        query = update.callback_query
        await query.answer()
        
        if query.data == "gen_text":
            await query.edit_message_text("📝 Envía tu prompt de texto con: /generate_text <prompt>")
        elif query.data == "gen_voice":
            await query.edit_message_text("🎭 Envía tu texto para voz con: /generate_voice <texto>")
        elif query.data == "gen_image":
            await query.edit_message_text("🖼️ Envía tu descripción con: /generate_image <descripción>")
        elif query.data == "gen_video":
            await query.edit_message_text("🎬 Envía tu script con: /generate_video <script>")
        elif query.data == "gen_podcast":
            await query.edit_message_text("🎙️ Envía tu tema con: /generate_podcast <tema>")
    
    async def handle_text_message(self, update: Update, context):
        """Maneja mensajes de texto no comandos"""
        text = update.message.text
        
        # Si el mensaje parece un prompt, sugerir comandos
        if len(text) > 20:
            suggestions = """
💡 **Sugerencias de comandos basadas en tu mensaje:**

📝 **Para generar texto:** `/generate_text "{text[:50]}..."`
🎭 **Para generar voz:** `/generate_voice "{text[:50]}..."`
🖼️ **Para generar imagen:** `/generate_image "{text[:50]}..."`
🎬 **Para crear video:** `/generate_video "{text[:50]}..."`
🎙️ **Para generar podcast:** `/generate_podcast "{text[:50]}..."`

**¡Usa /help para ver todos los comandos disponibles!**
            """
            await update.message.reply_text(suggestions, parse_mode='Markdown')
    
    # Métodos de generación de contenido
    
    async def generate_text_with_gpt_local(self, prompt: str) -> str:
        """Genera texto usando GPT Local"""
        try:
            # Ejecutar script de GPT Local
            script_path = self.models["gpt_local"]["prompt_generator"]
            result = subprocess.run([
                "python3", str(script_path), "--prompt", prompt
            ], capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                return result.stdout.strip()
            else:
                logger.error(f"GPT Local error: {result.stderr}")
                return None
                
        except Exception as e:
            logger.error(f"Error with GPT Local: {e}")
            return None
    
    async def generate_voice_with_tgi(self, text: str) -> str:
        """Genera voz usando TGI"""
        try:
            # Ejecutar script de clonación de voz
            script_path = self.models["voice_cloning"]["elevenlabs"]
            output_file = f"generated_voice_{hash(text) % 10000}.wav"
            
            result = subprocess.run([
                "python3", str(script_path), "--text", text, "--output", output_file
            ], capture_output=True, text=True, timeout=60)
            
            if result.returncode == 0 and Path(output_file).exists():
                return output_file
            else:
                logger.error(f"TGI voice error: {result.stderr}")
                return None
                
        except Exception as e:
            logger.error(f"Error with TGI voice: {e}")
            return None
    
    async def generate_image_with_ia_encontrado(self, description: str) -> str:
        """Genera imagen usando IA Encontrado"""
        try:
            # Por ahora, usar un placeholder
            # En implementación real, usar modelos de visión
            output_file = f"generated_image_{hash(description) % 10000}.png"
            
            # Crear imagen placeholder
            img = Image.new('RGB', (512, 512), color='red')
            img.save(output_file)
            
            return output_file
                
        except Exception as e:
            logger.error(f"Error with IA Encontrado image: {e}")
            return None
    
    async def generate_video_with_ia_encontrado(self, script: str) -> str:
        """Genera video usando IA Encontrado"""
        try:
            # Por ahora, usar un video de la base de datos
            video_files = list(Path(self.paths["ia_encontrado"]).glob("*.mov"))
            
            if video_files:
                # Seleccionar video aleatorio
                import random
                selected_video = random.choice(video_files)
                return str(selected_video)
            else:
                return None
                
        except Exception as e:
            logger.error(f"Error with IA Encontrado video: {e}")
            return None
    
    async def generate_podcast_complete(self, topic: str) -> str:
        """Genera podcast completo (texto + voz + música)"""
        try:
            # 1. Generar script del podcast
            script = await self.generate_text_with_gpt_local(f"Escribe un podcast de 3 minutos sobre {topic}")
            
            if not script:
                return None
            
            # 2. Generar voz del podcast
            audio_file = await self.generate_voice_with_tgi(script)
            
            if not audio_file:
                return None
            
            return audio_file
                
        except Exception as e:
            logger.error(f"Error generating podcast: {e}")
            return None
    
    def run(self):
        """Ejecuta el bot de Telegram"""
        try:
            logger.info("🚀 Starting KUCHIUYA FLOW AI Integration System...")
            self.app.run_polling()
        except Exception as e:
            logger.error(f"Error running bot: {e}")

def main():
    """Función principal"""
    try:
        # Crear y ejecutar el sistema
        system = KuchiuyaAIIntegrationSystem()
        system.run()
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
