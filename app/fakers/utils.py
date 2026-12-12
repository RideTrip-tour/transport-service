from collections.abc import Callable
from math import asin, cos, radians, sin, sqrt
from typing import TypeVar

T = TypeVar("T")


def calculate_distance(
    lat1: float,
    lng1: float,
    lat2: float,
    lng2: float,
) -> float:
    earth_radius = 6_371_000

    lat1, lng1, lat2, lng2 = map(
        radians,
        (lat1, lng1, lat2, lng2),
    )

    delta_lat = lat2 - lat1
    delta_lng = lng2 - lng1

    a = sin(delta_lat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(delta_lng / 2) ** 2

    return 2 * earth_radius * asin(sqrt(a))


def get_nearest_objects[T: object](
    objects: list[T],
    lat: float,
    lng: float,
    distance: int,
    get_coordinates: Callable[[T], tuple[float, float]],
) -> list[T]:
    nearest_objects = [
        (
            obj,
            calculate_distance(
                lat,
                lng,
                *get_coordinates(obj),
            ),
        )
        for obj in objects
    ]

    return [
        obj
        for obj, obj_distance in sorted(
            nearest_objects,
            key=lambda item: item[1],
        )
        if obj_distance <= distance
    ]
