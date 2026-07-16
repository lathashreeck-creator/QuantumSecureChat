import asyncio
import websockets
import json
import random
from quantum_utils import (
    generate_alice_blocks, encode_qubits, bob_measure_qubits, 
    calculate_qber, convert_bits_to_aes_key
)
from crypto_utils import encrypt_message, decrypt_message

async def run_quantum_secure_session():
    uri = "ws://127.0.0.1:8000/ws/chat"
    try:
        async with websockets.connect(uri, subprotocols=["text"]) as websocket:
            print("="*60)
            print("  STARTING RUNTIME: QUANTUM KEY DISTRIBUTION SIMULATION (BB84)  ")
            print("="*60)
            
            # --- QUANTUM PHASE ---
            num_qubits = 600  
            print(f"\n[*] Alice generating {num_qubits} quantum states...")
            a_bits, a_bases = generate_alice_blocks(num_qubits)
            circuits = encode_qubits(a_bits, a_bases)
            
            print("[*] Bob choosing measurement bases randomly...")
            b_bases = [random.randint(0, 1) for _ in range(num_qubits)]
            
            print("[*] Simulating physical transmission & measurement via AerSimulator...")
            b_bits = bob_measure_qubits(circuits, b_bases)
            
            # --- SIFTING PHASE ---
            print("[*] Performing public channel basis sifting...")
            matching_indices = [i for i in range(num_qubits) if a_bases[i] == b_bases[i]]
            
            alice_sifted = [a_bits[i] for i in matching_indices]
            bob_sifted = [b_bits[i] for i in matching_indices]
            
            # --- VERIFICATION PHASE ---
            qber = calculate_qber(alice_sifted, bob_sifted, sample_size=20)
            print(f"    -> Calculated QBER: {qber * 100:.2f}%")
            
            if qber > 0.11:
                print("[x] CRITICAL ALERT: Eavesdropper detected! Aborting.")
                return
            
            if len(alice_sifted) < 256:
                print("[x] Error: Not enough matching bits generated.")
                return
                
            alice_key = convert_bits_to_aes_key(alice_sifted)
            bob_key = convert_bits_to_aes_key(bob_sifted)
            print(f"[✓] Shared Secret Quantum Key established successfully!")
            
            # --- DYNAMIC CHAT INTERACTION PHASE ---
            print("\n" + "-"*50)
            secret_chat_msg = input("Enter the secret message you want Alice to send: ")
            print(f"\n[Alice Plaintext]: {secret_chat_msg}")
            
            # Encrypt the message using the Qiskit generated key
            ciphertext, iv, tag = encrypt_message(secret_chat_msg, alice_key)
            payload = {"ciphertext": ciphertext, "iv": iv, "tag": tag}
            
            # Transmit packet over WebSocket pipeline
            await websocket.send(json.dumps(payload))
            print(f"[Network Payload Sent]: {payload}")
            
            # Capture the loopback broadcast from the FastAPI backend
            network_reply = await websocket.recv()
            received_data = json.loads(network_reply)
            
            # Bob decrypts with his identical copy of the key
            processed_output = decrypt_message(
                received_data["ciphertext"], received_data["iv"], received_data["tag"], bob_key
            )
            print(f"[Bob Decrypted Result]: '{processed_output}'")
            print("-"*50)
            
            # --- CLEAN TEARDOWN ---
            print("[*] Closing secure session smoothly...")
            await websocket.close()
            print("[✓] Session closed cleanly.\n")
            
    except Exception as e:
        print(f"[x] Session aborted: {e}")

if __name__ == "__main__":
    asyncio.run(run_quantum_secure_session())