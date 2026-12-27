import os
import requests


def get_routes(origin, destination):
    api_key = os.environ['TOMTOM_API_KEY']

    locations = f'{origin[0]},{origin[1]}:{destination[0]},{destination[1]}'
    url = f'https://api.tomtom.com/routing/1/calculateRoute/{locations}/json'

    params = {
        'key': api_key,
        'travelMode': 'truck',
        'maxAlternatives': 2,
        'routeRepresentation': 'polyline',
        'routeType': 'fastest'
    }

    try:
        response = requests.get(url, params=params, timeout=30)
    except requests.RequestException:
        raise RuntimeError('Could not connect to routing API') from None

    if not response.ok:
        raise RuntimeError(f'Routing API error: {response.status_code}')

    return response.json()['routes']


def parse_route(route):
    summary = route['summary']
    distance_miles = summary['lengthInMeters'] / 1609.344
    duration_seconds = summary['travelTimeInSeconds']

    points = []

    for leg in route['legs']:
        for point in leg['points']:
            points.append((point['latitude'], point['longitude']))

    return {
        'distance_miles': distance_miles,
        'duration_seconds': duration_seconds,
        'points': points
    }