from fastapi import APIRouter
router = APIRouter()
@router.get("/ping")
def ping():
    return {"message":"pong"}
@router.get("/coords")
def coords(lat:float, lon:float):
    return {"lat":lat,"lon":lon,"ok":True}
