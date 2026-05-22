# Defined constants and requirements
# Top Level Aircraft Requirements (TLARs)

# SPP Payload: 
NUM_PAX = 100  # Number of passengers
PAX_WEIGHT = 100  # kg per passenger, including luggage
VIP_WEIGHT = 4500  # kg for VIP S-Class
CARGO_WEIGHT = 10000  # kg for additional cargo

# MPL -Max structural payload
MAX_STRUCTURAL_PAYLOAD = 50000  # kg

# Cargo (Standard Container required)
CARGO_VOLUME = 75  # m^3 required for cargo
# further Cargo requirements:
CARGO_FILL_RATE = 0.9  # 90% fill rate for containers
MAX_CONTAINER_MASS = 1000  # kg (example value, adjust as needed)

# Range with SPP
RANGE_NM = 10500  # nm with standard planned payload

# Reserve
RESERVE_TIME_MIN = 30  # min holding
RESERVE_DIVERSION_NM = 200  # nm diversion
CONTINGENCY_PERCENT = 0.03  # 3% contingency

# Take-off field length
TOFL_M = 3200  # TOFL in meters (ISA, 15°C, MSL, MTOW)

# Initial Cruise altitude
ICA = 31000  # ≥ 31000 ft

# Cruise speed
CRUISE_SPEED_MA = 0.82  # Cruise speed in Mach (≥ Ma 0.82)

# Approach speed
APPROACH_SPEED_KTS = 150  # Approach speed in knots (sea level ISA, 15°C, @MLW)

# Wing span
WING_SPAN_M = 80  # Maximum wingspan in meters (ICAO Annex 14 Code F)
