from .geo import haversine_miles


def build_checkpoints(points, interval_miles):
    """
    points: the route as a list of (lat, lon) tuples.
    interval_miles: gap between checkpoints (for example 10, 25 or 50).

    Returns a list of dicts: {"lat", "lon", "miles_from_start"},
    starting at the origin and ending at the destination.
    """
    if len(points) < 2:
        raise ValueError("A route needs at least two points")
    if interval_miles <= 0:
        raise ValueError("interval_miles must be positive")

    checkpoints = [
        {"lat": points[0][0], "lon": points[0][1], "miles_from_start": 0.0}
    ]
    travelled = 0.0              # miles covered up to the start of this gap
    next_mark = interval_miles   # distance of the next checkpoint to place

    for start, end in zip(points, points[1:]):
        gap = haversine_miles(start[0], start[1], end[0], end[1])
        if gap == 0:
            continue

        # a long gap may contain several marks, so use while, not if
        while travelled + gap >= next_mark:
            fraction = (next_mark - travelled) / gap
            checkpoints.append({
                "lat": start[0] + (end[0] - start[0]) * fraction,
                "lon": start[1] + (end[1] - start[1]) * fraction,
                "miles_from_start": next_mark,
            })
            next_mark += interval_miles

        travelled += gap

    # always finish with the destination, so we know the weather on arrival
    if travelled - checkpoints[-1]["miles_from_start"] > 1e-9:
        checkpoints.append({
            "lat": points[-1][0],
            "lon": points[-1][1],
            "miles_from_start": travelled,
        })

    return checkpoints