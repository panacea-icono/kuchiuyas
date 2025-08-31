"""
🐷 KUCHIUYA FLOW - Constructor de Metadatos para NFTs
Sistema para crear metadatos estándar para NFTs en Algorand
"""

import json
import hashlib
import base64
from datetime import datetime
from typing import Dict, List, Optional, Any
from pathlib import Path


class MetadataBuilder:
    """
    Constructor de metadatos para NFTs siguiendo estándares de Algorand
    """
    
    def __init__(self):
        """Inicializar el constructor de metadatos"""
        self.standard_attributes = {
            'background': ['libertario', 'satirico', 'revolucionario', 'cerdo', 'porcino'],
            'personality': ['irreverente', 'critico', 'humoristico', 'filosofico', 'politico'],
            'rarity': ['comun', 'raro', 'epico', 'legendario', 'mitico'],
            'generation': ['gen1', 'gen2', 'gen3', 'gen4', 'gen5'],
            'power_level': ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']
        }
    
    def create_nft_metadata(
        self,
        name: str,
        description: str,
        image_path: str,
        attributes: Dict[str, str],
        collection_name: str = "Kuchiuyas Satíricos",
        collection_description: str = "NFTs satíricos libertarios en Algorand",
        external_url: str = "",
        animation_url: str = ""
    ) -> Dict[str, Any]:
        """
        Crear metadatos completos para un NFT siguiendo estándares de Algorand
        
        Args:
            name: Nombre del NFT
            description: Descripción del NFT
            image_path: Ruta a la imagen del NFT
            attributes: Atributos del NFT
            collection_name: Nombre de la colección
            collection_description: Descripción de la colección
            external_url: URL externa del NFT
            animation_url: URL de animación (opcional)
            
        Returns:
            Dict con metadatos del NFT
        """
        # Metadatos base siguiendo estándares de Algorand
        metadata = {
            "name": name,
            "description": description,
            "image": self._get_image_url(image_path),
            "external_url": external_url or f"https://kuchiuyas.com/nft/{self._generate_nft_id(name)}",
            "animation_url": animation_url,
            "attributes": self._build_attributes(attributes),
            "properties": self._build_properties(
                name, description, image_path, collection_name, collection_description
            ),
            "collection": {
                "name": collection_name,
                "description": collection_description,
                "family": "Kuchiuyas"
            },
            "creator": {
                "name": "Dr. Ignacio Tapia Vargas",
                "email": "drtapiavargas@gmail.com",
                "website": "https://kuchiuyas.com"
            },
            "created_at": datetime.now().isoformat(),
            "blockchain": "Algorand",
            "standard": "ARC-3",
            "version": "1.0.0"
        }
        
        return metadata
    
    def create_collection_metadata(
        self,
        name: str,
        description: str,
        base_url: str,
        total_supply: int,
        traits: Dict[str, List[str]]
    ) -> Dict[str, Any]:
        """
        Crear metadatos para una colección completa
        
        Args:
            name: Nombre de la colección
            description: Descripción de la colección
            base_url: URL base para los metadatos
            total_supply: Suministro total de NFTs
            traits: Rasgos disponibles en la colección
            
        Returns:
            Dict con metadatos de la colección
        """
        collection_metadata = {
            "name": name,
            "description": description,
            "image": f"{base_url}/collection.png",
            "external_url": f"{base_url}/collection",
            "properties": {
                "total_supply": total_supply,
                "base_url": base_url,
                "traits": traits,
                "rarity_distribution": self._calculate_rarity_distribution(traits, total_supply)
            },
            "collection": {
                "name": name,
                "family": "Kuchiuyas",
                "standard": "ARC-3"
            },
            "creator": {
                "name": "Dr. Ignacio Tapia Vargas",
                "email": "drtapiavargas@gmail.com",
                "website": "https://kuchiuyas.com"
            },
            "created_at": datetime.now().isoformat(),
            "blockchain": "Algorand"
        }
        
        return collection_metadata
    
    def create_kuchiuya_traits(self, personality_type: str = "random") -> Dict[str, str]:
        """
        Generar rasgos aleatorios para un Kuchiuya
        
        Args:
            personality_type: Tipo de personalidad ('random', 'libertario', 'satirico', 'revolucionario')
            
        Returns:
            Dict con rasgos del Kuchiuya
        """
        import random
        
        if personality_type == "random":
            personality_type = random.choice(['libertario', 'satirico', 'revolucionario'])
        
        traits = {
            "background": random.choice(self.standard_attributes['background']),
            "personality": random.choice(self.standard_attributes['personality']),
            "rarity": random.choice(self.standard_attributes['rarity']),
            "generation": random.choice(self.standard_attributes['generation']),
            "power_level": random.choice(self.standard_attributes['power_level']),
            "philosophy": self._get_philosophy_trait(personality_type),
            "catchphrase": self._get_catchphrase(personality_type),
            "special_ability": self._get_special_ability(personality_type),
            "weakness": self._get_weakness(personality_type),
            "favorite_food": random.choice(['jamón', 'tocino', 'salchichas', 'panceta', 'chorizo']),
            "political_affiliation": random.choice(['libertario', 'anarcocapitalista', 'minarquista', 'voluntarista']),
            "satire_level": random.choice(['suave', 'medio', 'fuerte', 'nuclear', 'apocalíptico'])
        }
        
        return traits
    
    def _build_attributes(self, attributes: Dict[str, str]) -> List[Dict[str, Any]]:
        """
        Construir lista de atributos en formato estándar
        
        Args:
            attributes: Diccionario de atributos
            
        Returns:
            Lista de atributos en formato estándar
        """
        formatted_attributes = []
        
        for trait_type, value in attributes.items():
            # Calcular rareza del atributo
            rarity = self._calculate_trait_rarity(trait_type, value)
            
            formatted_attributes.append({
                "trait_type": trait_type.replace('_', ' ').title(),
                "value": str(value),
                "rarity": rarity,
                "display_type": self._get_display_type(trait_type)
            })
        
        return formatted_attributes
    
    def _build_properties(
        self,
        name: str,
        description: str,
        image_path: str,
        collection_name: str,
        collection_description: str
    ) -> Dict[str, Any]:
        """
        Construir propiedades del NFT
        
        Args:
            name: Nombre del NFT
            description: Descripción del NFT
            image_path: Ruta a la imagen
            collection_name: Nombre de la colección
            collection_description: Descripción de la colección
            
        Returns:
            Dict con propiedades del NFT
        """
        # Calcular hash de la imagen
        image_hash = self._calculate_file_hash(image_path)
        
        properties = {
            "files": [
                {
                    "uri": self._get_image_url(image_path),
                    "type": "image/png",
                    "hash": image_hash
                }
            ],
            "category": "image",
            "collection": {
                "name": collection_name,
                "description": collection_description
            },
            "creator": "Dr. Ignacio Tapia Vargas",
            "blockchain": "Algorand",
            "standard": "ARC-3"
        }
        
        return properties
    
    def _get_image_url(self, image_path: str) -> str:
        """Obtener URL de la imagen (IPFS o local)"""
        if image_path.startswith('ipfs://'):
            return image_path
        elif image_path.startswith('http'):
            return image_path
        else:
            # Por ahora retornamos la ruta local
            # TODO: Implementar subida a IPFS
            return f"file://{image_path}"
    
    def _generate_nft_id(self, name: str) -> str:
        """Generar ID único para el NFT"""
        content = f"{name}{datetime.now().isoformat()}"
        return hashlib.sha256(content.encode()).hexdigest()[:16]
    
    def _calculate_trait_rarity(self, trait_type: str, value: str) -> str:
        """Calcular rareza de un rasgo"""
        if trait_type in self.standard_attributes:
            total_options = len(self.standard_attributes[trait_type])
            if total_options <= 5:
                return "común"
            elif total_options <= 10:
                return "raro"
            else:
                return "epico"
        return "único"
    
    def _get_display_type(self, trait_type: str) -> str:
        """Obtener tipo de visualización para un rasgo"""
        if trait_type in ['power_level', 'generation']:
            return "number"
        elif trait_type in ['rarity']:
            return "boost_percentage"
        else:
            return "string"
    
    def _calculate_file_hash(self, file_path: str) -> str:
        """Calcular hash SHA-256 de un archivo"""
        try:
            with open(file_path, 'rb') as f:
                content = f.read()
            return hashlib.sha256(content).hexdigest()
        except Exception:
            return "unknown"
    
    def _calculate_rarity_distribution(self, traits: Dict[str, List[str]], total_supply: int) -> Dict[str, int]:
        """Calcular distribución de rareza en la colección"""
        distribution = {}
        
        for trait_type, values in traits.items():
            for value in values:
                # Distribuir NFTs de manera equilibrada
                count = max(1, total_supply // len(values))
                distribution[f"{trait_type}_{value}"] = count
        
        return distribution
    
    def _get_philosophy_trait(self, personality_type: str) -> str:
        """Obtener rasgo filosófico según el tipo de personalidad"""
        philosophies = {
            'libertario': 'Propiedad privada absoluta',
            'satirico': 'Sátira como arma política',
            'revolucionario': 'Revolución pacífica del mercado'
        }
        return philosophies.get(personality_type, 'Individualismo radical')
    
    def _get_catchphrase(self, personality_type: str) -> str:
        """Obtener frase característica según el tipo de personalidad"""
        catchphrases = {
            'libertario': '¡El mercado libre es la respuesta!',
            'satirico': '¡Ridiculizar al poder es mi deber!',
            'revolucionario': '¡Abajo el estado, arriba la libertad!'
        }
        return catchphrases.get(personality_type, '¡Oink oink libertario!')
    
    def _get_special_ability(self, personality_type: str) -> str:
        """Obtener habilidad especial según el tipo de personalidad"""
        abilities = {
            'libertario': 'Inmunidad a impuestos',
            'satirico': 'Sátira devastadora',
            'revolucionario': 'Revolución instantánea'
        }
        return abilities.get(personality_type, 'Resistencia al control estatal')
    
    def _get_weakness(self, personality_type: str) -> str:
        """Obtener debilidad según el tipo de personalidad"""
        weaknesses = {
            'libertario': 'Regulaciones gubernamentales',
            'satirico': 'Censura',
            'revolucionario': 'Burocracia'
        }
        return weaknesses.get(personality_type, 'Intervención estatal')
    
    def save_metadata(self, metadata: Dict[str, Any], output_path: str):
        """
        Guardar metadatos en un archivo JSON
        
        Args:
            metadata: Metadatos a guardar
            output_path: Ruta del archivo de salida
        """
        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Metadatos guardados en: {output_file}")
    
    def load_metadata(self, file_path: str) -> Dict[str, Any]:
        """
        Cargar metadatos desde un archivo JSON
        
        Args:
            file_path: Ruta del archivo de metadatos
            
        Returns:
            Dict con los metadatos cargados
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"❌ Error cargando metadatos: {e}")
            return {}
