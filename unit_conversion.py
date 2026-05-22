def lb_per_h_lbf2kg_per_N_h(SFC_lb_per_h_lbf):
    # Conversion factors
    lb_to_kg = 0.45359237
    lbf_to_N = 4.44822162

    # SFC in lb/(h*lbf)
    SFC_lb_per_h_lbf = 0.55

    # Convert SFC to kg/(N*h)
    SFC_kg_per_N_h = SFC_lb_per_h_lbf * (lb_to_kg / lbf_to_N)
    return SFC_kg_per_N_h

def lb2kg(lb):
    return lb * 0.45359237

def kg2lb(kg):
    return kg * 4.44822162

def klbf2N(REFERENCE_TAKEOFF_THRUST_PER_ENGINE_KLBF):
    # Conversion factors
    lbf_to_N = 4.44822162

    # Convert REFERENCE_TAKEOFF_THRUST_PER_ENGINE_KLBF to N
    REFERENCE_TAKEOFF_THRUST_PER_ENGINE_N = 1000 * lbf_to_N * REFERENCE_TAKEOFF_THRUST_PER_ENGINE_KLBF
    return REFERENCE_TAKEOFF_THRUST_PER_ENGINE_N

def kg_per_N_h2h_inverse(SFC_kg_per_N_h):
    SFC_h_inverse = SFC_kg_per_N_h * 9.81

    return SFC_h_inverse


def mach2kmh(mach, sound_speed_m_per_s=343):  # 343 m/s is the speed of sound at sea level
    speed_m_per_s = mach * sound_speed_m_per_s
    speed_km_per_h = speed_m_per_s * 3.6
    return speed_km_per_h


def NM2KM(nautical_miles):
    return nautical_miles * 1.852

def KM2NM(kilometer):
    return kilometer / 1.852

def kg2lb(mass_kg):
    return mass_kg * 2.20462262

def lb2kg(mass_kg):
    return mass_kg / 2.20462262

def ft2m(altitude_ft):
    return altitude_ft * 0.3048

def m2ft(altitude_ft):
    return altitude_ft / 0.3048

def knot2ms(speed_knot):
    speed_ms = speed_knot/1.994
    return speed_ms