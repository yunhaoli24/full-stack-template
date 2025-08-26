from fastapi import APIRouter
from .websocket import router as ws_router
from .ping import router as ping_router

router = APIRouter()
router.include_router(ws_router)
router.include_router(ping_router, prefix="/ping")
