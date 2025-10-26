import math

def goldilocks_zone(mass):

    luminosity = mass**3.5

    start = .95 * math.sqrt(luminosity)
    end = 1.37 * math.sqrt(luminosity)
    #print([start, end])
    return [start, end]



goldilocks_zone(1)
goldilocks_zone(0.5)
goldilocks_zone(6)
goldilocks_zone(3.7)
goldilocks_zone(20)