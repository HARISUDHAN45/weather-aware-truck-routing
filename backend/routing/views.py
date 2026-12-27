from math import isfinite
from .risk import checkpoint_risk
from django.http import JsonResponse

def health(request):
    return JsonResponse({"status": "ok"})

def calculate_risk(request):
    try:
        wind = float(request.GET['wind'])
        rain = float(request.GET['rain'])
        snow = float(request.GET['snow'])
        load = float(request.GET['load'])
    except (KeyError, ValueError):
        return JsonResponse({'error': 'Enter all four numeric values'}, status=400)

    if any(not isfinite(x) or x < 0 for x in [wind, rain, snow, load]):
        return JsonResponse({'error': 'Values must be finite and non-negative'}, status=400)

    risk = checkpoint_risk(wind, rain, snow, load)
    return JsonResponse({'risk': risk.name})