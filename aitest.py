import sys
import unittest
import math
from typing import *
from dataclasses import dataclass

sys.setrecursionlimit(10**6)

calpoly_email_addresses = ["ttumur@calpoly.edu"]

# -----------------------------
# Data Classes
# -----------------------------

@dataclass(frozen=True)
class GlobeRect:
    """Represents a rectangular-ish region of the globe."""
    lo_lat: float
    hi_lat: float
    west_long: float
    east_long: float


@dataclass(frozen=True)
class Region:
    """A named region with a GlobeRect and terrain type."""
    rect: GlobeRect
    name: str
    terrain: str   # "ocean", "mountains", "forest", "other"


@dataclass(frozen=True)
class RegionCondition:
    """Describes a Region at a point in time."""
    region: Region
    year: int
    population: int
    ghg_rate: float  # tons CO2/year


# -----------------------------
# Functions
# -----------------------------

def emissions_per_capita(rc: RegionCondition) -> float:
    """Return tons CO2 per person per year. Raise ValueError if pop=0."""
    if rc.population == 0:
        raise ValueError("Population is 0")
    return rc.ghg_rate / rc.population


def area(rect: GlobeRect) -> float:
    """Return area of GlobeRect in km^2 using spherical geometry."""
    R = 6371.0  # Earth radius in km
    lo = math.radians(rect.lo_lat)
    hi = math.radians(rect.hi_lat)
    west = math.radians(rect.west_long)
    east = math.radians(rect.east_long)

    width = (east - west) % (2 * math.pi)
    result = R**2 * width * (math.sin(hi) - math.sin(lo))
    return max(result, 0.0)


def emissions_per_square_km(rc: RegionCondition) -> float:
    """Return tons CO2 per km^2 per year. Raise ValueError if area=0."""
    a = area(rc.region.rect)
    if a == 0:
        raise ValueError("Area is 0")
    return rc.ghg_rate / a


def densest(regions: list[RegionCondition]) -> str:
    """Return name of region with highest population density (per km^2)."""
    return max(
        regions,
        key=lambda rc: rc.population / max(area(rc.region.rect), 1e-9)
    ).region.name


def project_condition(rc: RegionCondition, years: int) -> RegionCondition:
    """Project RegionCondition forward by given years, using terrain growth rates."""
    growth_rates = {
        "ocean": 0.0001,
        "mountains": 0.0005,
        "forest": -0.00001,
        "other": 0.0003,
    }
    g = growth_rates.get(rc.region.terrain, 0.0)

    new_pop = int(rc.population * ((1 + g) ** years))
    # emissions scale with population
    new_ghg = rc.ghg_rate * (new_pop / rc.population if rc.population > 0 else 1.0)

    return RegionCondition(rc.region, rc.year + years, new_pop, new_ghg)


# -----------------------------
# Examples
# -----------------------------

city1 = RegionCondition(
    Region(GlobeRect(40, 41, -74, -73), "New York City", "other"),
    2024, 8400000, 50000000.0
)

city2 = RegionCondition(
    Region(GlobeRect(34, 35, -119, -118), "Los Angeles", "other"),
    2024, 4000000, 30000000.0
)

ocean = RegionCondition(
    Region(GlobeRect(-10, 10, -160, -140), "Pacific Ocean Section", "ocean"),
    2024, 100000, 1000000.0
)

calpoly = RegionCondition(
    Region(GlobeRect(35, 36, -121, -120), "Cal Poly SLO Region", "forest"),
    2024, 30000, 200000.0
)

example_region_conditions = [city1, city2, ocean, calpoly]

if __name__ == "__main__":
    print("Per capita NYC:", emissions_per_capita(city1))
    print("Area of ocean:", area(ocean.region.rect))
    print("Emissions per km^2 LA:", emissions_per_square_km(city2))
    print("Densest region:", densest(example_region_conditions))
    print("Projection 10 years, Cal Poly:", project_condition(calpoly, 10))
