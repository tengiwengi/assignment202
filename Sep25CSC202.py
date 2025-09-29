import sys
import unittest
import math
from typing import *
from dataclasses import dataclass
calpoly_email_addresses = ["ttumur@calpoly.edu"]
sys.setrecursionlimit(10**6)

Type1: TypeAlias = str

x : Type1 : "some string"

Type2 : TypeAlias = int

y: Type2 = 34

@dataclass(frozen=true)
class MyProductType:
    field1 : Type1
    field2 : Type2

class Tests(unittest.TestCase):
    def test_example_1(self):
        self.assertEqual(14,14)

if(__name__ == '__main__'):
    unittest.main()

#---------------------------------------------------

MySumType : TypeAlias = Union[int,str]

x : TypeAlias = 4353
y : TypeAlias = "some strings"

#-----------------------------------------------------

Nation : TypeAlias = str

 
# must be 'ocean', 'forest', 'beach', or 'other'
Terrain : TypeAlias = Union[Literal['ocean'], Literal['beach'], Literal['forest'], Literal['other']]

t : Terrain = 'ocean'

@dataclass(frozen=True)
class Region:
    terrain = Terrain


# in [90, 90]
Latitude : TypeAlias: float

class GlobeRect:
    # <= 'max_lat'
    min_lat : Latitude
    # >= 'min_lat'
    max_lat : Latitude

    # Do NOT write this in a @dataclass-decorated class
    def __post_init__(self, min_lat, max_lat):
        self.min_lat = min.lat
        self.max_lat = max.lat
        if self.min_lat > self.max_lat:
            raise ValueError("Let me know I messed up")

@dataclass(frozen=True)
class Student: 
    name : str
    nation_of_origin: str
    pid : int
    # Zero means no SSN. None explains this.
    ssn : Union[int, None]

class Tests(unittest.TestCase)
    def test_example_1(self):
        self.assertEqual(14,14)

if(__name__ = '__main__')
    unittest.main()

#Return the students in 'db', including only the students with the 
# indicated 'nation' of origin if 'nation' is not None
def get_students(db : Database, nation : Union[None, Nation]):
    pass

all_students = get_students(some_database, None)
students_from_canada = get_students(some_databse, 'Canada')

#----------------------------------------------------------------------------

LinkedList: TypeAlias = Union[None, "LLNodde"]

@dataclass(frozen=True)
class = LLNode:
    value : Any
    rest: LinkedList

ll : LinkedList = None
ll = LLNode(5, None)
ll = LLNode(5, LLNode(1 , None))
ll = LLNode(5, LLNode(1 , LLNode(-4, LLNode(10, None))))



#-------------------------------------------------------------------------------

@dataclass(frozen = True)
class Database:
    Values : LinkedList

#-------------------------------------------------------------------------------

LinkedList: TypeAlias = Union[None, "LLNodde"]

@dataclass(frozen=True)
class = LLNode:
    value : int
    rest: LinkedList

#return the length of 'll'
def ll_len(ll : LinkedList) -> int:
    if ll is None:
        return 0
    else:
        # we are inside an LLNode
        return 1 + ll_len(ll.rest)

class Tests(unittest.TestCase):
    def test_ll(self):
        self.assertEqual(ll_len(None), 0)
        self.assertEqual(ll_len(LLNode(1,None)), 1)
        self.assertEqual(ll_len(LLNode(1, LLNode(2, None))), 2)
        self.assertEqual(ll_len(LLNode(1, LLNode(2, LLNode(3,None))) ) , 3)
if (__name__ = '__main__')
    unittest.main()