import math

def breguet(SFC, LD, vel = None, range_km = None, duration_h = None, fuel_fraction_duration = None, fuel_fraction_range = None):
    if SFC == None or LD == None:
        raise ValueError("Missing input parameters SFC_h or LD")
    if range_km == None and duration_h != None and fuel_fraction_duration != None and fuel_fraction_range != None:
        pass
    if duration_h == None and range_km != None and fuel_fraction_range != None and fuel_fraction_duration != None:
        pass
    if duration_h == None and range_km == None and fuel_fraction_range != None and fuel_fraction_duration == None:
        range_km = vel*LD/SFC*math.log(1/fuel_fraction_range)
        return range_km
    if fuel_fraction_duration == None and range_km == None and duration_h != None:
        fuel_fraction_duration = math.exp(-SFC / LD * duration_h)
        return fuel_fraction_duration
    if fuel_fraction_range == None and range_km != None and duration_h == None and vel != None:
        fuel_fraction_range = math.exp(-SFC / (LD * vel) * range_km)
        return fuel_fraction_range
    if fuel_fraction_range == None and range_km == None and duration_h == None and fuel_fraction_duration != None:
        duration_h = LD/SFC*math.log(1/fuel_fraction_duration)
        return duration_h	
