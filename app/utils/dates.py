from datetime import datetime
def validate_yyyymmdd(s:str):
    datetime.strptime(s,"%Y%m%d")
def iso(s:str):
    return datetime.strptime(s,"%Y%m%d").date().isoformat()
