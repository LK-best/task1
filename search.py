import sys
from io import BytesIO
import requests
from PIL import Image
from dop_file import geocode, get_coordinates, et_everething


if len(sys.argv) < 2:
    toponym_to_find = input("Введите адрес: ")
else:
    toponym_to_find = " ".join(sys.argv[1:])

toponym = geocode(toponym_to_find)

if not toponym:
    print("Ничего не найдено!")
    sys.exit(1)

lon, lat = get_coordinates(toponym)
dx, dy = et_everething(toponym)
address = toponym["metaDataProperty"]["GeocoderMetaData"]["text"]

print(f"Адрес: {address}")
print(f"Координаты: {lon}, {lat}")
print(f"Размеры: {dx:.6f} x {dy:.6f}")

map_params = {
    "ll": f"{lon},{lat}",
    "spn": f"{dx},{dy}",
    "pt": f"{lon},{lat},pm2rdl",
    "apikey": "f3a0fe3a-b07e-4840-a1da-06f18b2ddf13"
}

response = requests.get("https://static-maps.yandex.ru/v1", params=map_params)

if not response:
    print(f"Ошибка карты: {response.status_code}")
    sys.exit(1)

im = BytesIO(response.content)
opened_image = Image.open(im)
opened_image.show()