# app/routers/power.py
from fastapi import APIRouter, Query, HTTPException
from cachetools import TTLCache
from hashlib import sha1
import json

from app.utils.dates import validate_yyyymmdd, iso
from app.domain.rename_map import RENAME, REQUESTED
from app.services.nasa_power import fetch_daily_json, fetch_processed_csv

router = APIRouter(prefix="/power", tags=["power"])
cache = TTLCache(maxsize=500, ttl=21600)
ck = lambda p: sha1(json.dumps(p, sort_keys=True).encode()).hexdigest()

@router.get("/daily")
async def daily(
    lat: float = Query(..., ge=-90, le=90),
    lon: float = Query(..., ge=-180, le=180),
    start: str = Query(..., min_length=8, max_length=8),
    end: str = Query(..., min_length=8, max_length=8),
    community: str = "AG",
):
    try:
        validate_yyyymmdd(start)
        validate_yyyymmdd(end)
    except ValueError:
        raise HTTPException(status_code=422, detail="date must be YYYYMMDD")

    payload = {"lat": lat, "lon": lon, "start": start, "end": end, "community": community, "route": "json"}
    key = ck(payload)
    if key in cache:
        return cache[key] | {"cached": True}

    raw, param = await fetch_daily_json(lat, lon, start, end, community)
    series = {
        RENAME.get(k, k): {iso(d): v for d, v in vmap.items() if v not in (None, -999.0)}
        for k, vmap in param.items()
    }
    resp = {"query": payload, "meta": raw.get("header", {}), "series": series, "cached": False}
    cache[key] = resp
    return resp

@router.get("/processed")
async def processed(
    lat: float = Query(..., ge=-90, le=90),
    lon: float = Query(..., ge=-180, le=180),
    start: str | None = None,
    end: str | None = None,
    community: str = "AG",
):
    from datetime import date

    if not (start and end):
        today = date.today()
        start = f"{today.year - 20}0101"
        end = today.strftime("%Y%m%d")
    else:
        try:
            validate_yyyymmdd(start)
            validate_yyyymmdd(end)
        except ValueError:
            raise HTTPException(status_code=422, detail="date must be YYYYMMDD")

    payload = {"lat": lat, "lon": lon, "start": start, "end": end, "community": community, "route": "processed"}
    key = ck(payload)
    if key in cache:
        return cache[key] | {"cached": True}

    series = await fetch_processed_csv(lat, lon, start, end, community)
    resp = {"query": payload, "series": series, "cached": False}
    cache[key] = resp
    return resp
