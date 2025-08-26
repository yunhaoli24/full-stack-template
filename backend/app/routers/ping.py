import time
from fastapi import APIRouter
from app import __version__

router = APIRouter()


@router.get("/")
async def ping():
    return time.time()


@router.get("/version")
async def version():
    return __version__
