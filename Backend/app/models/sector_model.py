from enum import Enum


class Sector(str, Enum):
    technology = "technology"
    pharmaceuticals = "pharmaceuticals"
    agriculture = "agriculture"
    finance = "finance"
    energy = "energy"