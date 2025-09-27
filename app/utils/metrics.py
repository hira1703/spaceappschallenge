import math

def _c_to_f(t): return t*9/5+32
def _f_to_c(t): return (t-32)*5/9

def heat_index_c(temp_c, rh_pct):
    if temp_c is None or rh_pct is None: return math.nan
    T=_c_to_f(float(temp_c)); R=max(0.0,min(100.0,float(rh_pct)))
    HI_simple=0.5*(T+61+((T-68)*1.2)+(R*0.094)); HI_avg=(HI_simple+T)/2
    use_simple=HI_avg<80
    HI=(-42.379+2.04901523*T+10.14333127*R-0.22475541*T*R
        -6.83783e-3*T*T-5.481717e-2*R*R+1.22874e-3*T*T*R
        +8.5282e-4*T*R*R-1.99e-6*T*T*R*R)
    if (R<13) and (80<=T<=112):
        s=max(0.0,(17-abs(T-95))/17); HI-=((13-R)/4)*math.sqrt(s)
    if (R>85) and (80<=T<=87): HI+=((R-85)/10)*((87-T)/5)
    if not ((T>=80) and (R>=40)): HI=T
    if use_simple: HI=HI_avg
    return _f_to_c(HI)

def dew_point_c(temp_c, rh_pct, a=17.625, b=243.04):
    if temp_c is None or rh_pct is None: return math.nan
    T=float(temp_c); RH=max(1e-6,min(100.0,float(rh_pct)))
    g=(a*T)/(b+T)+math.log(RH/100.0); return (b*g)/(a-g)

def classify_conditions(temp, wind, rain, rh):
    for v in (temp,wind,rain,rh):
        if v is None or (isinstance(v,float) and math.isnan(v)): return "unknown"
    if temp<5: return "very cold"
    if temp>30: return "very hot"
    if wind>10: return "very windy"
    if rain>10: return "very wet"
    if rh>80: return "uncomfortable (humid)"
    if 10<=temp<=25 and wind<5 and rain<1 and 30<=rh<=60: return "ideal/comfortable"
    return "normal"
