RENAME = {
  "T2M":"Temperature_C","T2M_MAX":"Temperature_Max_C","T2M_MIN":"Temperature_Min_C",
  "RH2M":"Relative_Humidity_pct","PRECTOTCORR":"Precipitation_mm",
  "WS10M":"Wind_Speed_ms","ALLSKY_SFC_SW_DWN":"Shortwave_Down_wpm2",
}
REQUESTED = ",".join(RENAME.keys())
