from loguru import logger
from fastapi import APIRouter, WebSocket


router = APIRouter()


@router.websocket("/websocket")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    logger.info("websocket connected")
    while True:
        data = await websocket.receive_text()

        await websocket.send_text(f"Success {data}")
