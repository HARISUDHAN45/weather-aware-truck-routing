from enum import IntEnum
class Risk(IntEnum):
    LOW = 0
    MODERATE = 1
    HIGH = 2
    SEVERE = 3
    NO_TRAVEL = 4
def wind_risk(wind_mph):
    """Turn a wind speed into a risk level."""
    if wind_mph < 25:
        return Risk.LOW
    elif wind_mph < 35:
        return Risk.MODERATE
    elif wind_mph < 45:
        return Risk.HIGH
    elif wind_mph < 55:
        return Risk.SEVERE
    else:
        return Risk.NO_TRAVEL

def rain_risk(rain_in_per_hr):
    """Turn a rain rate (inches/hour) into a risk level."""
    if rain_in_per_hr < 0.10:
        return Risk.LOW
    elif rain_in_per_hr < 0.25:
        return Risk.MODERATE
    elif rain_in_per_hr < 0.50:
        return Risk.HIGH
    elif rain_in_per_hr <= 1.00:
        return Risk.SEVERE
    else:
        return Risk.NO_TRAVEL


def snow_risk(snow_in_per_hr):
    """Turn a snow rate (inches/hour) into a risk level."""
    if snow_in_per_hr < 0.5:
        return Risk.LOW
    elif snow_in_per_hr < 1.0:
        return Risk.MODERATE
    elif snow_in_per_hr < 2.0:
        return Risk.HIGH
    elif snow_in_per_hr <= 3.0:
        return Risk.SEVERE
    else:
        return Risk.NO_TRAVEL

HEAVY_LOAD_NO_TRAVEL_LB = 30000   # above this, 45-54 mph wind = No Travel
HEAVY_LOAD_SEVERE_LB = 40000      # above this, 35-44 mph wind = Severe


def checkpoint_risk(wind_mph, rain_in_per_hr, snow_in_per_hr, load_lb):
    """Final risk level at one checkpoint, for a truck with this load."""
    level = max(
        wind_risk(wind_mph),
        rain_risk(rain_in_per_hr),
        snow_risk(snow_in_per_hr),
    )

    if 45 <= wind_mph < 55 and load_lb > HEAVY_LOAD_NO_TRAVEL_LB:
        level = max(level, Risk.NO_TRAVEL)
    elif 35 <= wind_mph < 45 and load_lb > HEAVY_LOAD_SEVERE_LB:
        level = max(level, Risk.SEVERE)

    return level    