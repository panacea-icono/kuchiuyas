"""
🐷 KUCHIUYA FLOW - Generador de Texto
Genera guiones satíricos usando GPT-4o con personalidad Kuchiuya
"""

import openai
from typing import Dict, Any
from .config import KUCHIUYA_PROMPTS

def generar_guion(tema: str, config: Dict[str, Any]) -> str:
    """
    Generar guion satírico usando GPT-4o
    
    Args:
        tema: Tema del guion a generar
        config: Configuración del sistema
        
    Returns:
        Guion generado en formato string
    """
    try:
        # Configurar OpenAI
        openai.api_key = config['openai']['api_key']
        
        # Construir prompt
        prompt = KUCHIUYA_PROMPTS['video_script'].format(tema=tema)
        
        # Agregar contexto de personalidad
        system_prompt = f"""
        {KUCHIUYA_PROMPTS['base_personality']}
        
        Contexto adicional:
        - Tono: {config['personality']['tone']}
        - Estilo: {config['personality']['style']}
        - Idioma: {config['personality']['language']}
        - Nivel de censura: {config['personality']['censorship_level']}
        """
        
        # Llamada a GPT-4o
        response = openai.ChatCompletion.create(
            model=config['openai']['model'],
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            max_tokens=config['openai']['max_tokens'],
            temperature=config['openai']['temperature']
        )
        
        guion = response.choices[0].message.content.strip()
        
        # Guardar guion generado
        output_path = config['paths']['outputs'] / f"guion_{tema.replace(' ', '_')}.txt"
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(guion)
        
        print(f"✅ Guion generado y guardado en: {output_path}")
        return guion
        
    except Exception as e:
        print(f"❌ Error generando guion: {e}")
        return generar_guion_fallback(tema)

def generar_guion_fallback(tema: str) -> str:
    """
    Generar guion básico si falla la API
    
    Args:
        tema: Tema del guion
        
    Returns:
        Guion básico generado
    """
    return f"""
    🐷 KUCHIUYA FLOW - Guion Satírico
    
    Tema: {tema}
    
    [INTRO - 15 segundos]
    ¡Oink oink, Porsuinus al ataque! Hoy vamos a hablar de {tema}, 
    porque alguien tiene que decir las verdades que el sistema no quiere que sepas.
    
    [DESARROLLO - 45 segundos]
    Mientras los borregos siguen creyendo en las instituciones tradicionales,
    los Kuchiuyas sabemos que {tema} es solo otra forma de control.
    
    La descentralización es la respuesta, hermanos cerdos.
    Blockchain, criptomonedas, y sobre todo: pensamiento crítico.
    
    No más narrativas impuestas. No más censura.
    ¡Es hora de que los cerdos tomemos el control!
    
    [CONCLUSIÓN - 15 segundos]
    Recuerda: donde otros ven cerdos, nosotros vemos conciencia satírica.
    Dale like si eres un Porsuinus de verdad.
    ¡Oink oink, libertad! 🐷
    
    #KuchiuyaFlow #LibertadPorcina #DescentralizaciónCreativa
    """

def generar_prompt_conversacion(mensaje: str, config: Dict[str, Any]) -> str:
    """
    Generar respuesta conversacional como Kuchiuya
    
    Args:
        mensaje: Mensaje del usuario
        config: Configuración del sistema
        
    Returns:
        Respuesta del bot Kuchiuya
    """
    try:
        openai.api_key = config['openai']['api_key']
        
        prompt = KUCHIUYA_PROMPTS['conversation'].format(mensaje=mensaje)
        system_prompt = KUCHIUYA_PROMPTS['base_personality']
        
        response = openai.ChatCompletion.create(
            model=config['openai']['model'],
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
            temperature=0.9
        )
        
        return response.choices[0].message.content.strip()
        
    except Exception as e:
        print(f"❌ Error en conversación: {e}")
        return f"¡Oink! Parece que hay problemas técnicos, pero un Kuchiuya nunca se rinde. Sobre {mensaje}: El sistema siempre quiere limitarnos, pero nosotros seguimos luchando por la libertad porcina. 🐷"

def extraer_escenas_del_guion(guion: str) -> list:
    """
    Extraer escenas individuales del guion para generar imágenes
    
    Args:
        guion: Guion completo
        
    Returns:
        Lista de descripciones de escenas
    """
    escenas = []
    
    # Buscar secciones del guion
    secciones = ['INTRO', 'DESARROLLO', 'CONCLUSIÓN']
    
    for seccion in secciones:
        if f'[{seccion}' in guion:
            inicio = guion.find(f'[{seccion}')
            fin = guion.find('[', inicio + 1)
            
            if fin == -1:
                contenido = guion[inicio:]
            else:
                contenido = guion[inicio:fin]
            
            # Extraer elementos visuales clave
            if 'INTRO' in seccion:
                escenas.append("Kuchiuya porcino satírico presentando el tema con energía rebelde")
            elif 'DESARROLLO' in seccion:
                escenas.append("Porsuinus explicando conceptos con gestos dramáticos y expresión crítica")
            else:
                escenas.append("Kuchiuya haciendo call to action con puño alzado y actitud libertaria")
    
    return escenas if escenas else [
        "Kuchiuya satírico hablando a cámara",
        "Porsuinus explicando conceptos",
        "Kuchiuya haciendo call to action"
    ]
