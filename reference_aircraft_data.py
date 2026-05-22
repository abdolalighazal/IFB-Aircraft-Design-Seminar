import math
import numpy as np

# Reference Aircraft Mass Information [kg]
MTOW = 279000  # Maximum Takeoff Weight
MLW = 195000   # Maximum Landing Weight
MZFW = 180000  # Maximum Zero Fuel Weight

# Weight Breakdown [kg]
STRUCTURE_WEIGHT = 78000
EQUIPPED_ENGINES_WEIGHT = 20000  # Engines + Nacelle
AUXILIARY_POWER_UNIT_WEIGHT = 500
SYSTEMS_WEIGHT = 8500
FURNISHINGS_WEIGHT = 8000
MWE = 115000  # Manufacturer's Weight Empty
OPERATOR_ITEMS_WEIGHT = 15000
OWE = 130000  # Operating Weight Empty

# Structure Details [kg]
WING_WEIGHT = 32000
FUSELAGE_WEIGHT = 26000
HORIZONTAL_TAIL_WEIGHT = 2200
VERTICAL_TAIL_WEIGHT = 1300
LANDING_GEAR_WEIGHT = 12000
PYLONS_WEIGHT = 4500

# System Details [kg]
BLEED_AIR_SYSTEM_WEIGHT = 750
FUEL_SYSTEM_WEIGHT = 700
HYDRAULIC_SYSTEM_WEIGHT = 1600
FIRE_PROTECTION_SYSTEM_WEIGHT = 250
ELECTRIC_SYSTEM_WEIGHT = 4000
AIR_CONDITIONING_SYSTEM_WEIGHT = 1200

# Reference Aircraft Performance Data
CLMAX_FULL_FLAPS_SLATS = 2.15  # Clmax with full flaps & slats
REFERENCE_LANDING_SPEED_KTS = 130  # Reference landing speed (Vref)
REFERENCE_TAKEOFF_THRUST_PER_ENGINE_KLBF = 70.0
TAKEOFF_FIELD_LENGTH_M = 3200  # Take-off field length (ISA +15°C, MTOW)

# Reference Aircraft - 10500 nm mission
PAYLOAD = 24500  # kg
# TAKE_OFF_WEIGHT_KG_FOR_10500_NM_MISSION = 279000 same as MTOW
CRUISE_MACH = 0.82
LD_OPTIMUM = 24.0  # L/D optimum (M0.82 / 35000 ft)
SFC = 0.55  # lb/(h*lbf) - SFC (M0.82 / 35000 ft)
INITIAL_CRUISE_ALTITUDE = 31000  # in ft
CRUISE_ALTITUDE = 35000 # in ft from polar
CLIMB_FUEL = 3800  # kg
CRUISE_FUEL = 111100  # kg
TAXI_TAKEOFF_DESCENT_FUEL = 1500  # kg
BLOCK_FUEL = 116400  # kg
RESERVES = 8800  # kg
TOTAL_FUEL_TO_BOARD = 125100  # kg

# Aerodynamic Polar for Mach 0.82, altitude 35000ft
#       C_L, C_D, L/D
POLAR = np.array([[0, 0.0108, 0.0], 
        [0.2, 0.0123, 16.2],
        [0.25, 0.0132, 19.0],
        [0.3, 0.0143, 21.0],
        [0.35, 0.0156, 22.4],
        [0.4, 0.0171, 23.4],
        [0.45, 0.0188, 23.9],
        [0.5, 0.0208, 24.0],
        [0.55, 0.0238, 23.1],
        [0.56, 0.0246, 22.7],
        [0.57, 0.0254, 22.4],
        [0.58, 0.0264, 22.0],
        [0.59, 0.0274, 21.5],
        [0.6, 0.0288, 20.9],
        [0.65, 0.0366, 17.7],
        [0.7, 0.0530, 13.2],
        [0.75, 0.0947, 7.9]])

# Aircraft Geometry
# Main wing
WING_AREA = 490.6 # m^2
WING_ASPECT_RATIO = 9.988 # -
WING_TAPER_RATIO = 0.2893 # -
WING_QUARTER_CHORD_SWEEP = 29.7 # deg
WING_THICK_1 = 0.1525 # -
WING_THICK_2 = 0.1127 # -
WING_THICK_3 = 0.099 # -
WING_THICK_4 = 0.104 # -
WING_POS_THICK = 0.5 # -, relative position of thickness , from Raymer p. 283
WING_MAC = 8.439 # m
WING_AREA_EXP = WING_AREA - 5.72*12.5 # m^2, measured from 3-view-drawing
WING_AREA_WET = WING_AREA_EXP *(1.977+0.52*WING_THICK_2) # m^2, from Raymer p. 150
WING_FORM_FACTOR = 1.1 # -, from Raymer p. 285
WING_INTERFER = 1.1 # -, Interference factor from Raymer p. 285
# Horizontal stabilizer
HST_AREA = 71.4 # m^2
HST_ASPECT_RATIO = 5.27 # -
HST_TAPER_RATIO = 0.378 # -
HST_QUARTER_CHORD_SWEEP = 30.0 # deg
HST_THICK = 0.088 # -
HST_POS_THICK = 0.5 # -, relative position of thickness, from Raymer p. 283
HST_VOL_COF = 0.483 # -
HST_MAC = 3.932 # m
HST_AREA_EXP = 61.8 # m^2, measured from 3-view-drawing
HST_AREA_WET = HST_AREA_EXP *(1.977+0.52*HST_THICK) # m^2, from Raymer p. 150
HST_INTERFER = 1.04 # -, Interference factor from Raymer p. 285
# Vertical stabilizer
VST_AREA = 45.2 # m^2
VST_ASPECT_RATIO = 1.524 # -
VST_TAPER_RATIO = 0.397 # -
VST_QUARTER_CHORD_SWEEP = 40.0 # deg
VST_THICK = 0.11 # -
VST_POS_THICK = 0.5 # -, relative position of thickness, from Raymer p. 283
VST_VOL_COF = 0.035 # -
VST_MAC = 5.788 # m
VST_AREA_EXP = 46.7 # m^2, measured from 3-view-drawing
VST_AREA_WET = VST_AREA_EXP *(1.977+0.52*VST_THICK) # m^2, from Raymer p. 150
VST_INTERFER = 1.04 # -, Interference factor from Raymer p. 285
# Fuselage
FUS_DIAM = 5.72 # m, measured from 3-view-drawing
FUS_LEN = 62.832 # m
FUS_AREA_TOP_SIDE = 291.7 # m^2, measured from 3-view-drawing
FUS_AREA_WET = math.pi * FUS_AREA_TOP_SIDE # m^2, from Raymer p. 151
FUS_INTERFER = 1 # -, Interference factor from Raymer p. 285
FUS_AFT_SWEEP = 7 # deg, Upsweep of centerline of aft fuselage
# Engine nacelles
ENG_DIAM = 3.7 # m, measured from 3-view-drawing
ENG_LEN = 7.4 # m, measured from 3-view-drawing
ENG_AREA_TOP_SIDE = 27.4 * 2 # m^2, measured from 3-view-drawing
ENG_AREA_WET = math.pi * ENG_AREA_TOP_SIDE # m^2, from Raymer p. 151
ENG_INTERFER = 1.5 # -, Interference factor from Raymer p. 285