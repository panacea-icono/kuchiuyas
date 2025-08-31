"""
🐷 KUCHIUYA FLOW - Generador de NFTs en Algorand
Sistema para crear y desplegar NFTs satíricos en la blockchain de Algorand
"""

import os
import json
import hashlib
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from datetime import datetime
import base64

from .algorand_client import AlgorandClient
from .metadata_builder import MetadataBuilder
from .config import load_config


class NFTGenerator:
    """
    Generador principal de NFTs para Kuchiuyas en Algorand
    """
    
    def __init__(self, config: Optional[Dict] = None):
        """
        Inicializar el generador de NFTs
        
        Args:
            config: Configuración del sistema
        """
        self.config = config or load_config()
        self.algorand_client = AlgorandClient(self.config)
        self.metadata_builder = MetadataBuilder()
        
        # Directorios para NFTs
        self.nft_dir = Path(self.config['paths']['data']) / 'nfts'
        self.nft_dir.mkdir(exist_ok=True)
        
        # Directorio para metadatos
        self.metadata_dir = self.nft_dir / 'metadata'
        self.metadata_dir.mkdir(exist_ok=True)
        
        # Directorio para assets
        self.assets_dir = self.nft_dir / 'assets'
        self.assets_dir.mkdir(exist_ok=True)
    
    def create_kuchiuya_nft(
        self,
        name: str,
        description: str,
        image_path: str,
        attributes: Dict[str, str],
        collection_name: str = "Kuchiuyas Satíricos",
        collection_description: str = "NFTs satíricos libertarios en Algorand"
    ) -> Dict:
        """
        Crear un NFT completo de Kuchiuya
        
        Args:
            name: Nombre del NFT
            description: Descripción del NFT
            image_path: Ruta a la imagen del NFT
            attributes: Atributos del NFT
            collection_name: Nombre de la colección
            collection_description: Descripción de la colección
            
        Returns:
            Dict con la información del NFT creado
        """
        try:
            # Generar ID único para el NFT
            nft_id = self._generate_nft_id(name, image_path)
            
            # Crear metadatos del NFT
            metadata = self.metadata_builder.create_nft_metadata(
                name=name,
                description=description,
                image_path=image_path,
                attributes=attributes,
                collection_name=collection_name,
                collection_description=collection_description
            )
            
            # Guardar metadatos localmente
            metadata_file = self.metadata_dir / f"{nft_id}.json"
            with open(metadata_file, 'w', encoding='utf-8') as f:
                json.dump(metadata, f, indent=2, ensure_ascii=False)
            
            # Subir imagen a IPFS (simulado por ahora)
            ipfs_hash = self._upload_to_ipfs(image_path)
            
            # Crear transacción en Algorand
            nft_transaction = self.algorand_client.create_nft_asset(
                name=name,
                unit_name=f"KUCHI-{nft_id[:8]}",
                total=1,
                decimals=0,
                url=ipfs_hash,
                metadata_hash=self._calculate_metadata_hash(metadata)
            )
            
            # Guardar información del NFT
            nft_info = {
                'id': nft_id,
                'name': name,
                'description': description,
                'image_path': image_path,
                'ipfs_hash': ipfs_hash,
                'metadata_file': str(metadata_file),
                'algorand_asset_id': nft_transaction.get('asset_id'),
                'transaction_id': nft_transaction.get('tx_id'),
                'created_at': datetime.now().isoformat(),
                'attributes': attributes,
                'collection': {
                    'name': collection_name,
                    'description': collection_description
                }
            }
            
            # Guardar información del NFT
            nft_info_file = self.nft_dir / f"{nft_id}_info.json"
            with open(nft_info_file, 'w', encoding='utf-8') as f:
                json.dump(nft_info, f, indent=2, ensure_ascii=False)
            
            print(f"✅ NFT '{name}' creado exitosamente!")
            print(f"🆔 ID: {nft_id}")
            print(f"🔗 IPFS: {ipfs_hash}")
            print(f"📁 Metadatos: {metadata_file}")
            
            return nft_info
            
        except Exception as e:
            print(f"❌ Error creando NFT: {e}")
            raise
    
    def create_collection(
        self,
        name: str,
        description: str,
        base_url: str,
        total_supply: int = 1000
    ) -> Dict:
        """
        Crear una colección de NFTs
        
        Args:
            name: Nombre de la colección
            description: Descripción de la colección
            base_url: URL base para los metadatos
            total_supply: Suministro total de NFTs
            
        Returns:
            Dict con la información de la colección
        """
        try:
            collection_id = hashlib.sha256(f"{name}{datetime.now().isoformat()}".encode()).hexdigest()[:16]
            
            collection_info = {
                'id': collection_id,
                'name': name,
                'description': description,
                'base_url': base_url,
                'total_supply': total_supply,
                'created_at': datetime.now().isoformat(),
                'nfts': []
            }
            
            # Guardar información de la colección
            collection_file = self.nft_dir / f"collection_{collection_id}.json"
            with open(collection_file, 'w', encoding='utf-8') as f:
                json.dump(collection_info, f, indent=2, ensure_ascii=False)
            
            print(f"✅ Colección '{name}' creada exitosamente!")
            print(f"🆔 ID: {collection_id}")
            print(f"📊 Suministro total: {total_supply}")
            
            return collection_info
            
        except Exception as e:
            print(f"❌ Error creando colección: {e}")
            raise
    
    def batch_create_nfts(
        self,
        collection_id: str,
        nft_data: List[Dict],
        batch_size: int = 10
    ) -> List[Dict]:
        """
        Crear múltiples NFTs en lote
        
        Args:
            collection_id: ID de la colección
            nft_data: Lista de datos de NFTs
            batch_size: Tamaño del lote
            
        Returns:
            Lista de NFTs creados
        """
        created_nfts = []
        
        for i in range(0, len(nft_data), batch_size):
            batch = nft_data[i:i + batch_size]
            print(f"🔄 Procesando lote {i//batch_size + 1} ({len(batch)} NFTs)")
            
            for nft_item in batch:
                try:
                    nft = self.create_kuchiuya_nft(
                        name=nft_item['name'],
                        description=nft_item['description'],
                        image_path=nft_item['image_path'],
                        attributes=nft_item.get('attributes', {}),
                        collection_name=nft_item.get('collection_name', 'Kuchiuyas Satíricos')
                    )
                    created_nfts.append(nft)
                    
                    # Actualizar colección
                    self._update_collection(collection_id, nft)
                    
                except Exception as e:
                    print(f"❌ Error creando NFT '{nft_item['name']}': {e}")
                    continue
        
        print(f"✅ Lote procesado. {len(created_nfts)} NFTs creados exitosamente!")
        return created_nfts
    
    def _generate_nft_id(self, name: str, image_path: str) -> str:
        """Generar ID único para el NFT"""
        content = f"{name}{image_path}{datetime.now().isoformat()}"
        return hashlib.sha256(content.encode()).hexdigest()[:16]
    
    def _upload_to_ipfs(self, image_path: str) -> str:
        """Subir imagen a IPFS (simulado)"""
        # TODO: Implementar subida real a IPFS
        # Por ahora retornamos un hash simulado
        with open(image_path, 'rb') as f:
            content = f.read()
        return f"ipfs://{hashlib.sha256(content).hexdigest()}"
    
    def _calculate_metadata_hash(self, metadata: Dict) -> str:
        """Calcular hash de los metadatos"""
        metadata_str = json.dumps(metadata, sort_keys=True, ensure_ascii=False)
        return base64.b64encode(hashlib.sha256(metadata_str.encode()).digest()).decode()
    
    def _update_collection(self, collection_id: str, nft: Dict):
        """Actualizar información de la colección"""
        collection_file = self.nft_dir / f"collection_{collection_id}.json"
        
        if collection_file.exists():
            with open(collection_file, 'r', encoding='utf-8') as f:
                collection = json.load(f)
            
            collection['nfts'].append({
                'id': nft['id'],
                'name': nft['name'],
                'asset_id': nft['algorand_asset_id']
            })
            
            with open(collection_file, 'w', encoding='utf-8') as f:
                json.dump(collection, f, indent=2, ensure_ascii=False)
    
    def list_nfts(self) -> List[Dict]:
        """Listar todos los NFTs creados"""
        nfts = []
        
        for file in self.nft_dir.glob("*_info.json"):
            with open(file, 'r', encoding='utf-8') as f:
                nft_info = json.load(f)
                nfts.append(nft_info)
        
        return sorted(nfts, key=lambda x: x['created_at'], reverse=True)
    
    def get_nft_by_id(self, nft_id: str) -> Optional[Dict]:
        """Obtener NFT por ID"""
        nft_file = self.nft_dir / f"{nft_id}_info.json"
        
        if nft_file.exists():
            with open(nft_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        
        return None

