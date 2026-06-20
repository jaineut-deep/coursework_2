from requests import get, HTTPError
from src.primary_aeroplanes import BaseAPIAeroplanes


class APIAeroplanes(BaseAPIAeroplanes):

    def __init__(self) -> None:
        self.openstreetmap_url = 'https://nominatim.openstreetmap.org/search'
        self.opensky_url = 'https://opensky-network.org/api/states/all?'
        self.aeroplanes = None

    def get_aeroplanes(self, country: str) -> str | None:
        #Headers с user-agent - обязательный параметр при запросе к nominatim.openstreetmap.
        #Вы можете использовать любое название вместо test-app/1.0, например просто test-app.
        headers_nominatim = {
            'User-Agent': 'test-app',
        }

        #Указываем параметры: в каком формате возвращать данные и максимальную длину списка стран в ответе.
        params_nominatim = {
            'country': country,
            'format': 'json',
            'limit': 1,
        }

        try:
            response = get(url=self.openstreetmap_url, params=params_nominatim, headers=headers_nominatim)
            response.raise_for_status()
        except ConnectionError as err:
            return f"{err}"
        except TimeoutError as err:
            return f"{err}"
        except HTTPError as err:
            return f"{err}"

        data = response.json()

        #Пример ответа от nominatim.openstreetmap можно посмотреть в задании курсовой.
        geo_coordinates = data[0].get('boundingbox')

        #Параметры для фильтрации самолетов по их географическим координатам.
        params = {
            'lamin': geo_coordinates[0],
            'lamax': geo_coordinates[1],
            'lomin': geo_coordinates[2],
            'lomax': geo_coordinates[3],
        }

        try:
            response = get(url=self.opensky_url, params=params)
            response.raise_for_status()
        except ConnectionError as err:
            return f"{err}"
        except TimeoutError as err:
            return f"{err}"
        except HTTPError as err:
            return f"{err}"

        self.aeroplanes = response.json()

        return self.aeroplanes


if __name__ == "__main__":
    api = APIAeroplanes()
    api.get_aeroplanes('Canada')
    print(api.aeroplanes)
