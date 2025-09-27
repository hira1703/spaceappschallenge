from fastapi import APIRouter, Query, HTTPException
from datetime import datetime
router = APIRouter(prefix="/risk", tags=["risk"])
@router.get("")
def risk(lat: float, lon: float, date: str=Query(..., min_length=8, max_length=8)):
    try: datetime.strptime(date,"%Y%m%d")
    except ValueError: raise HTTPException(status_code=422, detail="date must be YYYYMMDD")
    base=(abs(lat)+abs(lon))%100/100.0
    hot=round(min(1.0,0.3+0.4*base),2); cold=round(min(1.0,0.2+0.3*(1-base)),2)
    windy=round(min(1.0,0.25+0.5*((lat%10)/10)),2); wet=round(min(1.0,0.15+0.6*((lon%10)/10)),2)
    uncomfortable=round(min(1.0,0.5*hot+0.5*cold),2); conf=round(0.6+0.4*(1-abs((lat%5)-2.5)/2.5),2)
    return {"hot":hot,"cold":cold,"windy":windy,"wet":wet,"uncomfortable":uncomfortable,"confidence":conf}
