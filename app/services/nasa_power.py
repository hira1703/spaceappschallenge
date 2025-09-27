import httpx, csv, io
from . import __name__  # noqa
from app.domain.rename_map import RENAME, REQUESTED
from app.utils.metrics import heat_index_c, dew_point_c, classify_conditions

async def fetch_daily_json(lat, lon, start, end, community="AG"):
    url=( "https://power.larc.nasa.gov/api/temporal/daily/point"
          f"?parameters={REQUESTED}&start={start}&end={end}"
          f"&latitude={lat}&longitude={lon}&community={community}&format=JSON" )
    async with httpx.AsyncClient(timeout=60) as client:
        r=await client.get(url); r.raise_for_status(); raw=r.json()
    param=raw.get("properties",{}).get("parameter",{})
    return raw, param

async def fetch_processed_csv(lat, lon, start, end, community="AG"):
    url=( "https://power.larc.nasa.gov/api/temporal/daily/point"
          f"?parameters={REQUESTED}&community={community}"
          f"&longitude={lon}&latitude={lat}&start={start}&end={end}&format=CSV" )
    async with httpx.AsyncClient(timeout=120) as client:
        r=await client.get(url); r.raise_for_status(); lines=r.text.splitlines()
    idx=next(i for i,l in enumerate(lines) if l.startswith("YEAR"))
    reader=csv.DictReader(io.StringIO("\n".join(lines[idx:])))
    out={}
    from datetime import date as _d, datetime as _dt
    for row in reader:
        if row.get("YEAR") and row.get("MO") and row.get("DY"):
            dstr=str(_d(int(row["YEAR"]),int(row["MO"]),int(row["DY"])))
        elif row.get("YYYYMMDD"):
            dstr=str(_dt.strptime(row["YYYYMMDD"],"%Y%m%d").date())
        else:
            continue
        vals={}
        for k,new in RENAME.items():
            v=row.get(k); v=float(v) if v not in (None,"","-999","-999.0") else None
            if new=="Precipitation_mm" and v is not None and v<0: v=0.0
            vals[new]=v
        t,rh,ws,pr=vals.get("Temperature_C"),vals.get("Relative_Humidity_pct"),vals.get("Wind_Speed_ms"),vals.get("Precipitation_mm")
        hi=heat_index_c(t,rh); dp=dew_point_c(t,rh); cond=classify_conditions(t,ws,pr,rh)
        out[dstr]={**vals,"Heat_Index_C":None if str(hi)=="nan" else round(hi,2),
                         "Dew_Point_C":None if str(dp)=="nan" else round(dp,2),
                         "Condition":cond}
    return out
