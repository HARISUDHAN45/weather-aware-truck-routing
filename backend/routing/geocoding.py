import os
import requests


def geocode(place):
    api_key = os.environ['TOMTOM_API_KEY']
    url = 'https://api.tomtom.com/maps/orbis/places/geocode'

    headers = {
        'TomTom-Api-Key': api_key,
        'TomTom-Api-Version': '2',
        'Attributes': 'results.position,results.title'
    }

    params = {'query': place, 'maxResults': 1}

    response = requests.get(url, headers=headers, params=params, timeout=15)
    response.raise_for_status()

    results = response.json()['results']
    if not results:
        raise ValueError('Location not found')

    lon, lat = results[0]['position']['coordinates'][:2]
    return lat, lon