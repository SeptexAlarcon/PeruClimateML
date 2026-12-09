import requests 
url="https://power.larc.nasa.gov/api/temporal/daily/point"
params = {
    "start": "20200101",
    "end": "20251231",
    "latitude": -12.0464,
    "longitude": -77.0428,
    "community": "AG",
    "parameters": "T2M,T2M_MAX,T2M_MIN,PRECTOTCORR,RH2M,WS10M",
    "format":"CSV",
    "header": "true"
}
#"T2M,T2M_MAX,T2M_MIN,PRECTOTCORR,RH2M,WS10M" temperaturamedia, temperatura maxima, temperatura minima, precipitacion total corregida, humedad relativa a 2 metros, velocidad del viento a 10 metros
response = requests.get(url, params=params)
print(response.status_code)
with open("data/datos_climaticos.csv", "w", encoding="utf-8") as f:
    f.write(response.text)
