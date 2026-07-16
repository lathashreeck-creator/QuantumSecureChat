from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI()

# 🔓 FIXED: CORS Middleware configuration 
# This tells FastAPI to accept requests and connections from your React app
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Keep track of active connections
class ConnectionManager:
    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        print(f"[*] New secure connection established. Total clients: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)
        print(f"[-] Connection dropped. Total clients: {len(self.active_connections)}")

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            await connection.send_text(message)

manager = ConnectionManager()

@app.get("/")
def read_root():
    return {"status": "Quantum Secure Chat Backend Engine Running Live"}

# --- CLASSICAL LINK: REAL-TIME WEBSOCKET PIPELINE ---
@app.websocket("/ws/chat")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            # Receive incoming payload from frontend
            data = await websocket.receive_text()
            print(f"[Server Received Network Payload]: {data}")
            
            # Broadcast it back out to the active clients (Loopback simulation)
            await manager.broadcast(data)
            
    except WebSocketDisconnect:
        manager.disconnect(websocket)