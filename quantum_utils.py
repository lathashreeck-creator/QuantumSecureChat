import random
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def generate_alice_blocks(length: int):
    """Generates Alice's random raw bits and encoding bases (0=+, 1=X)."""
    bits = [random.randint(0, 1) for _ in range(length)]
    bases = [random.randint(0, 1) for _ in range(length)]
    return bits, bases

def encode_qubits(bits, bases):
    """Simulates quantum state preparation."""
    circuits = []
    for bit, base in zip(bits, bases):
        qc = QuantumCircuit(1, 1)
        if bit == 1:
            qc.x(0)
        if base == 1:  # Diagonal basis (X)
            qc.h(0)
        circuits.append(qc)
    return circuits

def bob_measure_qubits(circuits, bob_bases):
    """Simulates Bob measuring incoming qubits using his chosen bases."""
    simulator = AerSimulator()
    bob_bits = []
    
    for qc, base in zip(circuits, bob_bases):
        # If Bob chooses Diagonal basis, apply Hadamard gate before measurement
        if base == 1:
            qc.h(0)
        qc.measure(0, 0)
        
        # Execute individual qubit shot simulation
        result = simulator.run(qc, shots=1, memory=True).result()
        measured_bit = int(result.get_memory()[0])
        bob_bits.append(measured_bit)
        
    return bob_bits

def calculate_qber(alice_sifted, bob_sifted, sample_size=15):
    """Samples a subset of bits to detect if an eavesdropper (Eve) was present."""
    if len(alice_sifted) < sample_size:
        return 0.0
    
    sample_indices = random.sample(range(len(alice_sifted)), sample_size)
    errors = sum(1 for idx in sample_indices if alice_sifted[idx] != bob_sifted[idx])
    return errors / sample_size

def convert_bits_to_aes_key(bit_list):
    """Converts raw sitted bits into a 256-bit byte key for AES."""
    # We take the first 256 bits generated from the handshake
    bit_string = "".join(str(b) for b in bit_list[:256])
    byte_arr = bytearray()
    for i in range(0, len(bit_string), 8):
        byte_arr.append(int(bit_string[i:i+8], 2))
    return bytes(byte_arr)