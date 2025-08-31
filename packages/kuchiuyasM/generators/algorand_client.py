"""
🐷 KUCHIUYA FLOW - Cliente de Algorand
Cliente para interactuar con la blockchain de Algorand y crear NFTs
"""

import os
import json
import base64
from typing import Dict, Optional, Any
from pathlib import Path

try:
    from algosdk import account, mnemonic
    from algosdk.v2client import algod
    from algosdk.future import transaction
    from algosdk.future.transaction import AssetCreateTxn
    from algosdk.kmd import KMDClient
    from algosdk.wallet import Wallet
    ALGORAND_AVAILABLE = True
except ImportError:
    ALGORAND_AVAILABLE = False
    print("⚠️ Algorand SDK no disponible. Instala: pip install py-algorand-sdk")


class AlgorandClient:
    """
    Cliente para interactuar con la blockchain de Algorand
    """
    
    def __init__(self, config: Dict[str, Any]):
        """
        Inicializar cliente de Algorand
        
        Args:
            config: Configuración del sistema
        """
        if not ALGORAND_AVAILABLE:
            raise ImportError("Algorand SDK no está disponible")
        
        self.config = config
        self.network = os.getenv('ALGORAND_NETWORK', 'testnet')
        self.algod_address = self._get_algod_address()
        self.algod_token = os.getenv('ALGORAND_ALGOD_TOKEN', '')
        
        # Inicializar cliente
        self.algod_client = algod.AlgodClient(self.algod_token, self.algod_address)
        
        # Configurar cuenta
        self._setup_account()
    
    def _get_algod_address(self) -> str:
        """Obtener dirección del nodo Algorand según la red"""
        if self.network == 'mainnet':
            return "https://mainnet-api.algonode.cloud"
        elif self.network == 'testnet':
            return "https://testnet-api.algonode.cloud"
        else:
            return "http://localhost:4001"
    
    def _setup_account(self):
        """Configurar cuenta de Algorand"""
        # Intentar usar cuenta existente desde variables de entorno
        private_key = os.getenv('ALGORAND_PRIVATE_KEY')
        mnemonic_phrase = os.getenv('ALGORAND_MNEMONIC')
        
        if private_key:
            self.private_key = base64.b64decode(private_key)
            self.account_address = account.address_from_private_key(self.private_key)
        elif mnemonic_phrase:
            self.private_key = mnemonic.to_private_key(mnemonic_phrase)
            self.account_address = account.address_from_private_key(self.private_key)
        else:
            # Crear nueva cuenta para testing
            self.private_key = account.generate_account()[0]
            self.account_address = account.address_from_private_key(self.private_key)
            print(f"🔑 Nueva cuenta de test creada: {self.account_address}")
            print(f"📝 Mnemónico: {mnemonic.from_private_key(self.private_key)}")
        
        print(f"🏦 Cuenta Algorand: {self.account_address}")
    
    def get_account_info(self) -> Dict[str, Any]:
        """
        Obtener información de la cuenta
        
        Returns:
            Dict con información de la cuenta
        """
        try:
            account_info = self.algod_client.account_info(self.account_address)
            return {
                'address': self.account_address,
                'balance': account_info.get('amount', 0) / 1_000_000,  # Convertir de microALGOs
                'assets': account_info.get('assets', []),
                'status': account_info.get('status', 'Unknown')
            }
        except Exception as e:
            print(f"❌ Error obteniendo información de cuenta: {e}")
            return {}
    
    def get_network_status(self) -> Dict[str, Any]:
        """
        Obtener estado de la red
        
        Returns:
            Dict con estado de la red
        """
        try:
            status = self.algod_client.status()
            return {
                'network': self.network,
                'last_round': status.get('last-round', 0),
                'time_since_last_round': status.get('time-since-last-round', 0),
                'catchup_time': status.get('catchup-time', 0),
                'has_sync': status.get('has-sync', False)
            }
        except Exception as e:
            print(f"❌ Error obteniendo estado de red: {e}")
            return {}
    
    def create_nft_asset(
        self,
        name: str,
        unit_name: str,
        total: int = 1,
        decimals: int = 0,
        url: str = "",
        metadata_hash: str = "",
        note: str = ""
    ) -> Dict[str, Any]:
        """
        Crear un nuevo asset NFT en Algorand
        
        Args:
            name: Nombre del asset
            unit_name: Nombre de la unidad
            total: Cantidad total
            decimals: Decimales permitidos
            url: URL del asset (IPFS)
            metadata_hash: Hash de los metadatos
            note: Nota adicional
            
        Returns:
            Dict con información de la transacción
        """
        try:
            # Obtener parámetros de la red
            params = self.algod_client.suggested_params()
            
            # Crear transacción de creación de asset
            txn = AssetCreateTxn(
                sender=self.account_address,
                sp=params,
                total=total,
                decimals=decimals,
                default_frozen=False,
                manager=self.account_address,
                reserve=self.account_address,
                freeze=self.account_address,
                clawback=self.account_address,
                unit_name=unit_name,
                asset_name=name,
                url=url,
                metadata_hash=base64.b64decode(metadata_hash) if metadata_hash else b"",
                note=note.encode() if note else b""
            )
            
            # Firmar transacción
            stxn = txn.sign(self.private_key)
            
            # Enviar transacción
            txid = self.algod_client.send_transaction(stxn)
            print(f"📤 Transacción enviada: {txid}")
            
            # Esperar confirmación
            confirmed_txn = self._wait_for_confirmation(txid)
            
            # Obtener ID del asset
            asset_id = confirmed_txn.get('asset-index', 0)
            
            print(f"✅ Asset NFT creado exitosamente!")
            print(f"🆔 Asset ID: {asset_id}")
            print(f"🔗 Transacción: {txid}")
            
            return {
                'asset_id': asset_id,
                'tx_id': txid,
                'name': name,
                'unit_name': unit_name,
                'url': url
            }
            
        except Exception as e:
            print(f"❌ Error creando asset NFT: {e}")
            raise
    
    def transfer_nft(
        self,
        asset_id: int,
        receiver_address: str,
        amount: int = 1
    ) -> Dict[str, Any]:
        """
        Transferir NFT a otra dirección
        
        Args:
            asset_id: ID del asset a transferir
            receiver_address: Dirección del receptor
            amount: Cantidad a transferir
            
        Returns:
            Dict con información de la transacción
        """
        try:
            # Obtener parámetros de la red
            params = self.algod_client.suggested_params()
            
            # Crear transacción de transferencia
            txn = transaction.AssetTransferTxn(
                sender=self.account_address,
                sp=params,
                receiver=receiver_address,
                amt=amount,
                index=asset_id
            )
            
            # Firmar transacción
            stxn = txn.sign(self.private_key)
            
            # Enviar transacción
            txid = self.algod_client.send_transaction(stxn)
            print(f"📤 Transacción de transferencia enviada: {txid}")
            
            # Esperar confirmación
            confirmed_txn = self._wait_for_confirmation(txid)
            
            print(f"✅ NFT transferido exitosamente!")
            print(f"👤 Receptor: {receiver_address}")
            print(f"🔗 Transacción: {txid}")
            
            return {
                'tx_id': txid,
                'asset_id': asset_id,
                'receiver': receiver_address,
                'amount': amount
            }
            
        except Exception as e:
            print(f"❌ Error transfiriendo NFT: {e}")
            raise
    
    def get_asset_info(self, asset_id: int) -> Dict[str, Any]:
        """
        Obtener información de un asset
        
        Args:
            asset_id: ID del asset
            
        Returns:
            Dict con información del asset
        """
        try:
            asset_info = self.algod_client.asset_info(asset_id)
            return {
                'asset_id': asset_id,
                'name': asset_info.get('params', {}).get('name', ''),
                'unit_name': asset_info.get('params', {}).get('unit-name', ''),
                'total': asset_info.get('params', {}).get('total', 0),
                'decimals': asset_info.get('params', {}).get('decimals', 0),
                'url': asset_info.get('params', {}).get('url', ''),
                'manager': asset_info.get('params', {}).get('manager', ''),
                'reserve': asset_info.get('params', {}).get('reserve', ''),
                'freeze': asset_info.get('params', {}).get('freeze', ''),
                'clawback': asset_info.get('params', {}).get('clawback', '')
            }
        except Exception as e:
            print(f"❌ Error obteniendo información del asset: {e}")
            return {}
    
    def _wait_for_confirmation(self, txid: str, timeout: int = 10) -> Dict[str, Any]:
        """
        Esperar confirmación de una transacción
        
        Args:
            txid: ID de la transacción
            timeout: Tiempo máximo de espera en segundos
            
        Returns:
            Dict con información de la transacción confirmada
        """
        import time
        
        start_time = time.time()
        while time.time() - start_time < timeout:
            try:
                confirmed_txn = self.algod_client.pending_transaction_info(txid)
                if confirmed_txn.get('confirmed-round', 0) > 0:
                    return confirmed_txn
                time.sleep(1)
            except Exception:
                time.sleep(1)
        
        raise TimeoutError(f"Transacción {txid} no confirmada en {timeout} segundos")
    
    def get_testnet_faucet(self) -> bool:
        """
        Obtener ALGOs de testnet desde el faucet
        
        Returns:
            True si se obtuvieron ALGOs exitosamente
        """
        if self.network != 'testnet':
            print("⚠️ Faucet solo disponible en testnet")
            return False
        
        try:
            import requests
            
            # Faucet de Algorand testnet
            faucet_url = "https://bank.testnet.algorand.network/"
            payload = {
                "address": self.account_address,
                "amount": 100000000  # 100 ALGOs
            }
            
            response = requests.post(faucet_url, json=payload)
            
            if response.status_code == 200:
                print(f"💰 100 ALGOs obtenidos del faucet para {self.account_address}")
                return True
            else:
                print(f"❌ Error obteniendo ALGOs del faucet: {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Error con faucet: {e}")
            return False

