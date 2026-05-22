import unit_conversion as unit
import math
from mission_fuel_weight_new import *
import aircraft_constants_and_requirements as acr

# Updated Python code for iterative calculation using the provided convergence criterion
# Factors A, C for Jet Transport Aircraft and Factor D for composite wing aircraft from Raymer p.12ff
def iterative_mass_calculation(airplane, airplanes, fuel_fraction, m_2, m_P, m_N, A=1.02, C=-0.06, D=0.95, max_iterations=100):
    calib_factor = 1.0699209210537
    m_L_fraction = A * (unit.kg2lb(m_2))**C * D * calib_factor  # Initial calculation of mL based on the guess for m_0     # From Raymer p.13f
    tolerance = 0.005  # 0.5% tolerance for convergence

    for iteration in range(max_iterations):
        # Calculate new values of m0 and mL using the equations provided
        # Second class mass calculation
        new_m_9 = m_2 * m_L_fraction + m_P + m_N
        fuel_fraction = calculation_mission_fuel_fractions(airplanes, airplane, m_2, new_m_9)
        owe = get_m_L_fraction(airplane, airplanes, m_2, m_L_fraction, m_P, m_N)
        new_m2 = (m_P + m_N + owe) / (1 - fuel_fraction) # From Raymer p.12
        m_L_fraction = owe / new_m2
        print("MTOW-iteration:", iteration," New take-off mass:", new_m2, " New Operating empty mass:", owe, "New Operating Empty Weight Fraction:", m_L_fraction, "New fuel mass fraction:", fuel_fraction, "\n")                                                                                      

        # Check for convergence using the updated criterion
        check = abs((new_m2 - m_2)) / m_2
        if check < tolerance:
            print(f"Converged after {iteration + 1} iterations.\n")
            break

        # Update m2 for the next iteration
        m_2 = new_m2
    else:
        print("Did not converge.\n")

    return m_2, m_L_fraction*m_2

def get_m_L_fraction(airplane, airplanes, m_2, m_L_fraction, m_P, m_N):
    ref_ac = airplanes[0]
    
    mzfm = m_2 * m_L_fraction + acr.MAX_STRUCTURAL_PAYLOAD
    n_max = 2.5 # from CS23.337
    n_ult = 1.5 * n_max
    v_D = unit.NM2KM(365)/3.6 # Maximum Design speed A330 365 KTS

    wing_mass_calib_factor = 0.84592860892374 #0.81845104306246 #0.91082201978791
    wing_mass_factor = airplane.WING_MASS_FACTOR # High Lift and ailerons inclusive, +2% for spoilers, -5% for 2 wing mounted engines, -10% for 4 wing mounted engines, -5% for gear not attached on wing, -30% for strut braced wing
    wing_span = airplane.WING_SPAN
    wing_sweep_50 = airplane.WING_SWEEP_50
    wing_span_structure = wing_span/math.cos(wing_sweep_50/180*math.pi)
    wing_root_thickness = airplane.WING_THICK_1 * airplane.WING_CHORD_ROOT
    wing_area = airplane.WING_AREA
    
    hst_mass_calib_factor = 1.0710572168137
    hst_mass_factor = airplane.HST_MASS_FACTOR # k_H = 1.1 for variable-incidence tails (Flossentrimmung), k_H = 1.0 for fixed stabilizer
    hst_area = airplane.HST_AREA
    hst_sweep_50 = airplane.HST_SWEEP_25  #actually not exactly correct
    hst_lever = airplane.HST_LEVER #lever of stabilizer

    vst_mass_calib_factor = 1.1351965869019
    vst_mass_factor = airplane.VST_MASS_FACTOR
    vst_area = airplane.VST_AREA
    vst_sweep_50 = airplane.VST_SWEEP_25  #actually not exactly correct
    vst_span = math.sqrt(airplane.VST_AREA * airplane.VST_ASPECT_RATIO)

    fus_mass_calib_factor = 1.4928186164407 #1.437529038054 #1.1070796691565
    fus_mass_factor = airplane.FUS_MASS_FACTOR # +8% for pressured cabin, +4% for aft-fuselage mounted engines, +7% for gear attached on fuselage, +10% for freighter, -4% for landing gear and landing gear bays completely on wing
    fus_width_max = airplane.FUS_DIAM
    fus_height = airplane.FUS_DIAM
    fus_surface = airplane.FUS_AREA_WET
    
    F_to = unit.klbf2N(airplane.REFERENCE_TAKEOFF_THRUST_PER_ENGINE_KLBF)# per Enigne 
    pylon_mass_calib_factor = 0.014452003469583

    gear_mass_calib_factor = 1.03110999931
    gear_mass_factor = airplane.GEAR_MASS_FACTOR # gear_mass_factor = 1 for low wing, gear_mass_factor = 1.08 for high wing
    
    eng_mass_calib_factor = 1.0453532156261
    
    mass_WING = wing_mass_calib_factor * wing_mass_factor * mzfm*(6.67e-3*wing_span_structure**0.75*(1+math.sqrt(1.905/wing_span_structure))*n_ult**0.55*((wing_span_structure/wing_root_thickness)/(mzfm/wing_area))**0.3) #from Torenbeek "Synsthesis of Subsonic Airplane Design" p.280f.
    mass_HST = hst_mass_calib_factor * hst_mass_factor*4.882*hst_area*(11.9119*(hst_area**0.2*v_D/(1000*math.sqrt(math.cos(hst_sweep_50/180*math.pi))))-0.287) #from Aircraft Design II slides "Masse & Schwerpunkt" p.13
    mass_VST = vst_mass_calib_factor * vst_mass_factor*4.882*vst_area*(11.9119*(vst_area**0.2*v_D/(1000*math.sqrt(math.cos(vst_sweep_50/180*math.pi))))-0.287) #from Aircraft Design II slides "Masse & Schwerpunkt" p.13
    mass_FUS = fus_mass_calib_factor * fus_mass_factor*0.23 * math.sqrt(v_D*hst_lever/(fus_width_max+fus_height))*fus_surface**1.2 #from Aircraft Design II slides "Masse & Schwerpunkt" p.14
    mass_PYLONS = pylon_mass_calib_factor * F_to # two pylons for two engine
    mass_GEAR_NOSE = gear_mass_calib_factor * (9.1 + 0.082*m_2**0.75 + 0*m_2 + 2.97e-6*m_2**1.5) #from Aircraft Design II slides "Masse & Schwerpunkt" p.17
    mass_GEAR_MAIN = gear_mass_calib_factor * gear_mass_factor * ((18.1 + 0.131*m_2**0.75 + 0.019*m_2 + 2.23e-5*m_2**1.5)) #from Aircraft Design II slides "Masse & Schwerpunkt" p.17
    mass_GEAR = mass_GEAR_NOSE + mass_GEAR_MAIN
    mass_structure = mass_WING + mass_HST + mass_VST + mass_FUS + mass_PYLONS + mass_GEAR
    mass_ENG = airplane.EQUIPPED_ENGINES_WEIGHT
    #mass_ENG = 2*eng_mass_calib_factor*(0.25*unit.klbf2N(airplane.REFERENCE_TAKEOFF_THRUST_PER_ENGINE_KLBF)+2*8000)/9.81 # from Torenbeek "Advanced Aircraft Design" p.238
    mass_APU = airplane.AUXILIARY_POWER_UNIT_WEIGHT # kg, one APU Honeywell HGT1700 for Trent XWB engines
    # mass_APU = (ref_ac.AUXILIARY_POWER_UNIT_WEIGHT/ref_ac.MTOW) * m_2
    mass_SYSTEMS = (ref_ac.SYSTEMS_WEIGHT/ref_ac.MTOW) * m_2
    mass_furnishings = (ref_ac.FURNISHINGS_WEIGHT/ref_ac.MTOW) * m_2
    mass_Operator_Items = (ref_ac.OPERATOR_ITEMS_WEIGHT/ref_ac.MTOW) * m_2
    mass_OWE = mass_structure + mass_ENG + mass_APU + mass_SYSTEMS + mass_furnishings + mass_Operator_Items
    #print("\nNew Masses:")
    #print(m_2, mass_WING, mass_HST, mass_VST, mass_FUS, mass_PYLONS, mass_GEAR, mass_structure, mass_ENG, mass_APU, mass_SYSTEMS, mass_furnishings, mass_Operator_Items, mass_OWE)
    
    # Store values in Airplane class
    # Structure Details [kg]
    airplane.WING_WEIGHT = mass_WING
    airplane.FUSELAGE_WEIGHT = mass_FUS
    airplane.HORIZONTAL_TAIL_WEIGHT = mass_HST
    airplane.VERTICAL_TAIL_WEIGHT = mass_VST
    airplane.LANDING_GEAR_WEIGHT = mass_GEAR
    airplane.NOSE_GEAR_WEIGHT = mass_GEAR_NOSE
    airplane.MAIN_GEAR_WEIGHT = mass_GEAR_MAIN
    airplane.PYLONS_WEIGHT = mass_PYLONS

    # Weight Breakdown [kg]
    airplane.STRUCTURE_WEIGHT = mass_structure
    airplane.EQUIPPED_ENGINES_WEIGHT = mass_ENG # Engines + Nacelle
    airplane.AUXILIARY_POWER_UNIT_WEIGHT = mass_APU
    airplane.SYSTEMS_WEIGHT = mass_SYSTEMS
    airplane.FURNISHINGS_WEIGHT = mass_furnishings
    airplane.MWE = mass_structure + mass_ENG + mass_APU + mass_SYSTEMS  # Manufacturer's Weight Empty
    airplane.OPERATOR_ITEMS_WEIGHT = mass_Operator_Items
    airplane.OWE = mass_OWE  # Operating Weight Empty

    # System Details [kg]
    airplane.BLEED_AIR_SYSTEM_WEIGHT = (ref_ac.BLEED_AIR_SYSTEM_WEIGHT/ref_ac.MTOW) * m_2
    airplane.FUEL_SYSTEM_WEIGHT = (ref_ac.FUEL_SYSTEM_WEIGHT/ref_ac.MTOW) * m_2
    airplane.HYDRAULIC_SYSTEM_WEIGHT = (ref_ac.HYDRAULIC_SYSTEM_WEIGHT/ref_ac.MTOW) * m_2
    airplane.FIRE_PROTECTION_SYSTEM_WEIGHT = (ref_ac.FIRE_PROTECTION_SYSTEM_WEIGHT/ref_ac.MTOW) * m_2
    airplane.ELECTRIC_SYSTEM_WEIGHT = (ref_ac.ELECTRIC_SYSTEM_WEIGHT/ref_ac.MTOW) * m_2
    airplane.AIR_CONDITIONING_SYSTEM_WEIGHT = (ref_ac.AIR_CONDITIONING_SYSTEM_WEIGHT/ref_ac.MTOW) * m_2
    
    airplane.MTOW = m_2
    airplane.MZFW = mzfm

    return mass_OWE


