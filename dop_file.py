import requests


def geocode(address, api_key="8013b162-6b42-4997-9691-77b7074026e0"):
    server = "http://geocode-maps.yandex.ru/1.x/"
    params = {
        "apikey": api_key,
        "geocode": address,
        "format": "json"
    }
    response = requests.get(server, params=params)
    if not response:
        return None
    json_response = response.json()
    features = json_response["response"]["GeoObjectCollection"]["featureMember"]
    if not features:
        return None
    return features[0]["GeoObject"]


def get_coordinates(toponym):
    pos = toponym["Point"]["pos"]
    lon, lat = map(float, pos.split())
    return lon, lat


def et_everething(toponym):
    envelope = toponym["boundedBy"]["Envelope"]
    lower = envelope["lowerCorner"].split()
    upper = envelope["upperCorner"].split()
    dx = abs(float(upper[0]) - float(lower[0]))
    dy = abs(float(upper[1]) - float(lower[1]))
    return dx, dy
