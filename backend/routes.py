from fastapi import APIRouter
from backend.state import GLOBAL_STATE

router = APIRouter()

# ----------------------
# READ APIs
# ----------------------
@router.get("/health")
def health():
    return {"status": "ok"}

@router.get("/sentiment/global")
def get_global():
    return GLOBAL_STATE["global_sentiment"]

@router.get("/sentiment/aspect")
def get_aspect():
    return GLOBAL_STATE["aspect_sentiment"]

@router.get("/sentiment/geo")
def get_geo():
    return GLOBAL_STATE["geo_sentiment"]

# ----------------------
# WRITE APIs (🔥 NEW)
# ----------------------
@router.post("/update/global")
def update_global(data: dict):
    GLOBAL_STATE["global_sentiment"] = data
    return {"status": "updated"}

@router.post("/update/aspect/{aspect}")
def update_aspect(aspect: str, data: dict):
    GLOBAL_STATE["aspect_sentiment"][aspect] = data
    return {"status": "updated"}

@router.post("/update/geo/{region}")
def update_geo(region: str, data: dict):
    GLOBAL_STATE["geo_sentiment"][region] = data
    return {"status": "updated"}
