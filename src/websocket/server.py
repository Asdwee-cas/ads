"""WebSocket服务器"""

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from src.config.settings import settings
from src.utils.logger import get_logger
import json
from typing import Set

logger = get_logger(__name__)

app = FastAPI(title="Medical Consultation WebSocket")

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=settings.ALLOWED_CREDENTIALS,
)


class ConnectionManager:
    """WebSocket连接管理器"""

    def __init__(self):
        self.active_connections: Set[WebSocket] = set()

    async def connect(self, websocket: WebSocket):
        """处理连接"""
        await websocket.accept()
        self.active_connections.add(websocket)
        logger.info(f"Client connected. Total: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        """处理断开连接"""
        self.active_connections.discard(websocket)
        logger.info(f"Client disconnected. Total: {len(self.active_connections)}")

    async def broadcast(self, message: str):
        """广播消息"""
        for connection in self.active_connections:
            try:
                await connection.send_text(message)
            except Exception as e:
                logger.error(f"Error sending message: {str(e)}")

    async def send_personal(self, websocket: WebSocket, message: str):
        """发送个人消息"""
        try:
            await websocket.send_text(message)
        except Exception as e:
            logger.error(f"Error sending personal message: {str(e)}")


manager = ConnectionManager()


@app.websocket("/ws/consultation/{patient_id}")
async def websocket_consultation(websocket: WebSocket, patient_id: str):
    """WebSocket问诊端点"""
    await manager.connect(websocket)

    try:
        while True:
            # 接收客户端消息
            data = await websocket.receive_text()
            message = json.loads(data)

            logger.info(f"Received message from {patient_id}: {message}")

            # 处理消息
            response = await process_consultation_message(message, patient_id)

            # 发送响应
            await manager.send_personal(websocket, json.dumps(response))

    except WebSocketDisconnect:
        manager.disconnect(websocket)
        logger.info(f"Patient {patient_id} disconnected")

    except Exception as e:
        logger.error(f"WebSocket error: {str(e)}")
        manager.disconnect(websocket)


async def process_consultation_message(message: dict, patient_id: str) -> dict:
    """处理问诊消息

    Args:
        message: 消息内容
        patient_id: 患者ID

    Returns:
        dict: 响应消息
    """
    message_type = message.get("type")

    if message_type == "symptom_report":
        return {
            "type": "symptom_received",
            "status": "received",
            "acknowledgment": "已收到您的症状描述，正在分析...",
        }

    elif message_type == "vital_signs":
        return {
            "type": "vital_signs_received",
            "status": "received",
            "acknowledgment": "已记录您的生命体征数据",
        }

    else:
        return {
            "type": "error",
            "status": "error",
            "message": "未知的消息类型",
        }


if __name__ == "__main__":
    import uvicorn

    logger.info("Starting WebSocket server...")
    uvicorn.run(
        app,
        host=settings.API_HOST,
        port=8001,
        log_level=settings.LOG_LEVEL.lower(),
    )
