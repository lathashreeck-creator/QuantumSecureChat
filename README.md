# Quantum Secure Chat (BB84 QKD Engine & Dashboard)

A real-time, full-stack cryptographic communication platform that uses an integrated hardware-level simulation of the **BB84 Quantum Key Distribution (QKD)** protocol to establish mathematically unbreakable shared symmetric encryption keys over an active network layer.

---

## ??? System Architecture Pipeline

The application cleanly decouples physical-layer quantum mechanics simulation from high-performance classical transport application pipelines:

1. **Quantum Channel (Simulation):** Built using python-based state engines (`Qiskit` / `AerSimulator`). It models physical photon generation, multi-basis polarization modulation (+ and \), random base measurement matching mechanics, sifting calculations, and live **Quantum Bit Error Rate (QBER)** verification constraints.
2. **Classical Transport Layer:** A high-speed asynchronous **FastAPI** pipeline managing active state network channels using low-latency streaming **WebSockets**.
3. **Application Encryption Matrix:** A cryptographic implementation utilizing derived 256-bit symmetric quantum keys to shield string transmissions inside authenticated **AES-GCM** ciphertext envelopes.
4. **Interactive Monitoring Interface:** An active dark-theme dashboard designed in **React** & **Tailwind CSS**, rendering visual sifting grids, real-time activity metrics, and live log updates.

---

## ?? Technical Stack Matrix

* **Backend Runtime Architecture:** Python 3.11+, FastAPI, Uvicorn
* **Quantum Modeling Framework:** Qiskit, Qiskit-Aer Simulator Pipeline
* **Cryptographic Layer Platform:** PyCryptodome (Authenticated AES-256-GCM)
* **User Interface Asset Engine:** React v19, Vite, Tailwind CSS v4, Lucide React Icons

---

## ?? Installation & Workspace Setup

### 1. Provisioning the Python Backend Engine
Navigate into the backend project hub directory and initialize your local virtual execution sandbox:

```bash
cd D:/QuantumSecureChat
python -m venv venv
venv\Scripts\activate
pip install fastapi uvicorn qiskit qiskit-aer pycryptodome
```

Fire up the active development microservice pipeline runner:
```bash
uvicorn main:app --reload
```
The classical backend listener layer initializes live at http://127.0.0.1:8000.

### 2. Spinning Up the React UI Workspace Layout
Open a separate execution prompt layout grid container workspace instance window and run the standard dependency tree manager:

```bash
cd D:/quantum-secure-frontend
npm install
npm run dev
```
The visualization control interface console maps live to: http://localhost:5173/.

---

## ?? Live Metrics Control & Production Parameters

* **Simulated Optical Fiber Vector:** 1,024 Initial Transmitted Photons
* **Sifted Key Convergence Target:** ~512 Bits (Target Yield: 50%% matching efficiency)
* **Derived Production Symmetric Matrix:** 256-bit Key Length (AES Standard)
* **Security Intercept Threshold Constraint:** QBER <= 11%% (Automatic system shutdown triggers if intercept vectors distort physical states past this mathematical limit).
