import requests

#url api
url = "https://api.open-meteo.com/v1/forecast"

#parametros
params = {"latitude": -21.4436,
    "longitude": -65.7186,
    "current": "temperature_2m",
    "timezone": "America/La_Paz"}

#Peticion get al api 
get_requests = requests.get(url, params=params, timeout=10)

#Asigna informacion devuelta
datos = get_requests.json()
print(datos["current"]["temperature_2m"], "°C")
