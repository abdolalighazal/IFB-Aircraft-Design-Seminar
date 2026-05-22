import airplane_class_declaration as acd
import numpy as np


def initialise_airplanes():
    i = 1
    # Initialise reference aircraft
    airplanes = [acd.airplane("Reference Aircraft")] #Array for all aicrafts, first only Reference aircraft contained in this array
    

    # Current Version: Conventional Configuration, Trent XWB, elliptical cross-section
    for span in range (66, 67):
    #for upsweep in range (3, 7):
        airplanes.append(acd.airplane("Conventional configuration, Trent XWB, elliptical cross-section"))
        airplanes[i].REFERENCE_LANDING_SPEED_KTS = 150 # kts
        # Wing
        airplanes[i].WING_SPAN =  span #66 # # m wing span
        # Fuselage
        airplanes[i].FUS_HEIGHT = 5.29 # m Fuselage Height
        airplanes[i].FUS_WIDTH = 5.68 # m Fuselage Width
        airplanes[i].FUS_LEN = 60.35 # m Fuselage Width
        airplanes[i].FUS_MASS_FACTOR = (8-4+4.5)/100 + 1 # m Fuselage mass
        airplanes[i].FUS_AFT_SWEEP =   4 #upsweep
        # Engines Trent XWB
        airplanes[i].NAC_DIAM= 2.001*2 #m, from Type Certificate Data Sheet Trent XWB
        airplanes[i].NAC_LEN = 4.483 # m, from Type Certificate Data Sheet Trent XWB
        airplanes[i].EQUIPPED_ENGINES_WEIGHT = 20000 * 7277/6445# kg, from Type Certificate Data Sheet Trent XWB
        airplanes[i].SFC = 0.55 * (1-0.055) #* (1+0.006*3) #Mach correction is in airplane_class_decleration implemented
        # Higher cruise speed
        airplanes[i].CRUISE_MACH = 0.85
        airplanes[i].WING_SWEEP_0 = 35 # deg
        airplanes[i].WING_SWEEP_25 = 32 # deg

        i +=1

    """
    # Version 1: Conventional Configuration
    for span in range (60, 91):
        airplanes.append(acd.airplane("Conventional Configuration"))
        airplanes[i].REFERENCE_LANDING_SPEED_KTS = 150 # kts
        # Wing
        airplanes[i].WING_SPAN = span # m wing span
        # Fuselage
        airplanes[i].FUS_HEIGHT = 5.29 # m Fuselage Height
        airplanes[i].FUS_WIDTH = 5.68 # m Fuselage Width
        airplanes[i].FUS_LEN = 60.35 # m Fuselage Width
        i +=1
    

    # Version 2: High Wing
    for span in range (60, 91):
        airplanes.append(acd.airplane("High Wing"))
        airplanes[i].REFERENCE_LANDING_SPEED_KTS = 150 # kts
        # Wing
        airplanes[i].WING_SPAN = span # m wing span
        airplanes[i].WING_INTERFER = 1.0
        airplanes[i].WING_MASS_FACTOR = (2 - 5 - 5)/100 + 1 # High Lift and ailerons inclusive, +2% for spoilers, -5% for 2 wing mounted engines, -10% for 4 wing mounted engines, -5% for gear not attached on wing, -15% for strut braced wing
        # Fuselage
        airplanes[i].FUS_HEIGHT = 5.29 # m Fuselage Height
        airplanes[i].FUS_WIDTH = 5.68 # m Fuselage Width
        airplanes[i].FUS_LEN = 60.35 # m Fuselage Width
        airplanes[i].FUS_MASS_FACTOR = (8+7)/100 + 1 # +8% for pressured cabin, +4% for aft-fuselage mounted engines, +7% for gear attached on fuselage, +10% for freighter, -4% for landing gear and landing gear bays completely on wing
        # Gear
        airplanes[i].GEAR_MASS_FACTOR = 1.08 # gear_mass_factor = 1 for low wing, gear_mass_factor = 1.08 for high wing
        i +=1

    # Version 3: High Wing, T-Tail
    for span in range (60, 91):
        airplanes.append(acd.airplane("High Wing, T-Tail"))
        airplanes[i].REFERENCE_LANDING_SPEED_KTS = 150 # kts
        # Wing
        airplanes[i].WING_SPAN = span # m wing span
        airplanes[i].WING_INTERFER = 1.0
        airplanes[i].WING_MASS_FACTOR = (2 - 5 - 5)/100 + 1 # High Lift and ailerons inclusive, +2% for spoilers, -5% for 2 wing mounted engines, -10% for 4 wing mounted engines, -5% for gear not attached on wing, -15% for strut braced wing
        # Fuselage
        airplanes[i].FUS_HEIGHT = 5.29 # m Fuselage Height
        airplanes[i].FUS_WIDTH = 5.68 # m Fuselage Width
        airplanes[i].FUS_LEN = 60.35 # m Fuselage Width
        airplanes[i].FUS_MASS_FACTOR = (8+7)/100 + 1 # +8% for pressured cabin, +4% for aft-fuselage mounted engines, +7% for gear attached on fuselage, +10% for freighter, -4% for landing gear and landing gear bays completely on wing
        # Gear
        airplanes[i].GEAR_MASS_FACTOR = 1.08 # gear_mass_factor = 1 for low wing, gear_mass_factor = 1.08 for high wing
        # Vertical Stabilizer
        airplanes[i].VST_HST_POSTION = 1 # -, hst_height/vst_span : T-Tail = 1, conventional = 0, where is the HST on the VST mounted? -> increases the mass of VST
        airplanes[i].VST_AREA *= 0.9 # Roskam Part VI p.388 fig.10.15 -> effective aspect ratio of vertical stabilizer is 30% higher in T-Tail configuration in comparison to conventional empennage. -> Area could be reduced by 15% -> 10% is more conservative
        i +=1

    # Version 4: High strut-braced wing, T-Tail
    for span in range (60, 91):
        airplanes.append(acd.airplane("High strut-braced wing, T-Tail"))
        airplanes[i].REFERENCE_LANDING_SPEED_KTS = 150 # kts
        # Wing
        airplanes[i].WING_SPAN = span # m wing span
        airplanes[i].WING_INTERFER = 1.0*1.1 # -, Interference factor from Raymer p. 285, =1.0 For a high-wing, a mid-wing, or a well-filletted low wing, =1.1 - 1.4 for an unfilletted low wing, =1.1 for strut
        airplanes[i].WING_MASS_FACTOR = (2 - 5 - 5 - 15)/100 + 1 # High Lift and ailerons inclusive, +2% for spoilers, -5% for 2 wing mounted engines, -10% for 4 wing mounted engines, -5% for gear not attached on wing, -15% for strut braced wing
        # Fuselage
        airplanes[i].FUS_HEIGHT = 5.29 # m Fuselage Height
        airplanes[i].FUS_WIDTH = 5.68 # m Fuselage Width
        airplanes[i].FUS_LEN = 60.35 # m Fuselage Width
        airplanes[i].FUS_MASS_FACTOR = (8+7)/100 + 1 # +8% for pressured cabin, +4% for aft-fuselage mounted engines, +7% for gear attached on fuselage, +10% for freighter, -4% for landing gear and landing gear bays completely on wing
        # Gear
        airplanes[i].GEAR_MASS_FACTOR = 1.08 # gear_mass_factor = 1 for low wing, gear_mass_factor = 1.08 for high wing
        # Vertical Stabilizer
        airplanes[i].VST_HST_POSTION = 1 # -, hst_height/vst_span : T-Tail = 1, conventional = 0, where is the HST on the VST mounted? -> increases the mass of VST
        airplanes[i].VST_AREA *= 0.9
        i +=1
    """

    return airplanes