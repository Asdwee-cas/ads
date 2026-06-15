"""数据加密工具"""

from cryptography.fernet import Fernet
from src.config.settings import settings
import base64
import hashlib


class EncryptionUtil:
    """加密工具类"""

    def __init__(self, key: str = None):
        """初始化加密工具

        Args:
            key: 加密密钥
        """
        if key is None:
            key = settings.ENCRYPT_KEY

        # 使用SHA256生成256位密钥
        key_hash = hashlib.sha256(key.encode()).digest()
        self.cipher = Fernet(base64.urlsafe_b64encode(key_hash))

    def encrypt(self, data: str) -> str:
        """加密数据

        Args:
            data: 待加密数据

        Returns:
            str: 加密后的数据
        """
        encrypted = self.cipher.encrypt(data.encode())
        return encrypted.decode()

    def decrypt(self, encrypted_data: str) -> str:
        """解密数据

        Args:
            encrypted_data: 加密的数据

        Returns:
            str: 解密后的数据
        """
        decrypted = self.cipher.decrypt(encrypted_data.encode())
        return decrypted.decode()


# 全局加密工具实例
encryption_util = EncryptionUtil()
