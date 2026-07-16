import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

def generate_symmetric_key():
    """Generates a secure 256-bit (32 bytes) key."""
    # Later, this key will be generated dynamically via Qiskit BB84!
    return os.urandom(32)

def encrypt_message(plaintext: str, key: bytes):
    """Encrypts text using AES-GCM mode."""
    # GCM requires a unique 12-byte initialization vector (IV) for every message
    iv = os.urandom(12)
    
    encryptor = Cipher(
        algorithms.AES(key),
        modes.GCM(iv),
        backend=default_backend()
    ).encryptor()
    
    ciphertext = encryptor.update(plaintext.encode()) + encryptor.finalize()
    
    # Return the ciphertext, the IV, and the authentication tag as clean hex strings
    return ciphertext.hex(), iv.hex(), encryptor.tag.hex()

def decrypt_message(ciphertext_hex: str, iv_hex: str, tag_hex: str, key: bytes):
    """Decrypts AES-GCM ciphertext back to human-readable string."""
    ciphertext = bytes.fromhex(ciphertext_hex)
    iv = bytes.fromhex(iv_hex)
    tag = bytes.fromhex(tag_hex)
    
    decryptor = Cipher(
        algorithms.AES(key),
        modes.GCM(iv, tag),
        backend=default_backend()
    ).decryptor()
    
    decrypted_bytes = decryptor.update(ciphertext) + decryptor.finalize()
    return decrypted_bytes.decode()