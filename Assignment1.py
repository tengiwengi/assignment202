import sys
import unittest
import math
from typing import *
from dataclasses import dataclass
calpoly_email_addresses = ["ttumur@calpoly.edu"]
sys.setrecursionlimit(10**6)

#Latitude (-90,90)
Latitude : TypeAlias = float

#Longtitude (-180,180)
Longtitude : TypeAlias = float

@dataclass(frozen=True)
class GlobeRect:
    lo_lat : Latitude
    hi_lat : Latitude
    west_long : Longtitude
    east_long : Longtitude
    

    def __post_init__(self):
        if self.lo_lat > self.hi_lat:
            raise ValueError("Lower Latitude cannot be higher then the Upper Latitiude")

@dataclass(frozen=True)
class Region(GlobeRect):
        rect : int
        name: str 
        terrain: str

@dataclass(frozen=True)
class RegionCondition(Region):
    year : int
    population : int 
    ghg_rate : float

city1 = RegionCondition(
    lo_lat = (45),
    hi_lat = (65),
    west_long = (34),
    east_long = (56),
    rect = 10,
    name = "Oakland",
    terrain = "Forest",
    year = 2024,
    population = 400000,
    ghg_rate = 100000
)

city2 = RegionCondition(
    lo_lat = (45),
    hi_lat = (65),
    west_long = (34),
    east_long = (56),
    rect = 10,
    name = "Pacific",
    terrain = "Forest",
    year = 2024,
    population = 400000,
    ghg_rate = 100000
)

city3 = RegionCondition(
    lo_lat = (45),
    hi_lat = (65),
    west_long = (34),
    east_long = (56),
    rect = 10,
    name = "Cal Poly Slo",
    terrain = "Hills",
    year = 2024,
    population = 400000,
    ghg_rate = 100000
)

ocean = RegionCondition(
    lo_lat = (45),
    hi_lat = (65),
    west_long = (34),
    east_long = (56),
    rect = 10,
    name = "Pacific Ocean",
    terrain = "Ocean",
    year = 2024,
    population = 400000,
    ghg_rate = 100000
)


example_region_conditions = [city1, city2, city3, ocean]
def error(region : RegionCondition):
    if region.population == 0:
        raise ValueError("Population is 0")

def area(rect : GlobeRect) -> float
    radius_earth = 3963.1
    lo = math.radians(rect.lo_lat) 
    hi = math.radians(rect.hi_lat)
    west = math.radians(rect.west_long)
    east = math.radians(rect.east_long)
    width  = (west - east) * (2 * math.pi)
    result = (radius_earth ** 2) width * (math.pi * 2)
    

def display():
    i= 0 
    while i < len(example_region_conditions):
        rc = example_region_conditions[ i ]
        i += 1 
        ghg_rate = rc.ghg_rate
        population = rc.population
        emissions_per_person = ghg_rate / population
        population
    
        print( f"Name={city1.name}, Calculation={emissions_per_person}" )
        print( f"Name={city2.name}, Calculation={emissions_per_person}" )   
        print( f"Name={city3.name}, Calculation={emissions_per_person}" )
        print( f"Name={ocean.name}, Calculation={emissions_per_person}" )

display()

def newpop()




