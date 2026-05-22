import math
import reference_aircraft_data as ref_ac
import aircraft_constants_and_requirements as acr
import airplane_class_declaration as acd
from unit_conversion import *
from formulas import *
import international_standard_atmosphere as isa
import matplotlib.pyplot as plt

# Calculation of the fuel weight for the mission according to the phases mentioned in Roskam Part 1 Chapter 2.4
def calculation_initial_fuel_fractions(airplanes, airplane):
    
       # Define the weights and fuel fractions for each phase

       # Phase 0-1: Engine start and warm-up.
       # Phase 1-2: Taxi
       m_0_ref = ref_ac.OWE+ref_ac.PAYLOAD+(ref_ac.CLIMB_FUEL + ref_ac.CRUISE_FUEL + ref_ac.TAXI_TAKEOFF_DESCENT_FUEL + ref_ac.RESERVES)
       #Total fuel to board is 100kg less than the sum of all fuel
       m_2_ref = ref_ac.MTOW
       mass_fraction_2_0 = m_2_ref/m_0_ref
       # Calculate the fuel weight used in Phase 0-2
       fuel_used_0_2_ref = m_0_ref - m_2_ref
       print("\nInitial fuel calculation:")
       print(f"Fuel fraction for Engine start, warm-up and taxi: {mass_fraction_2_0}")

       # Phase 2-3: Take-off
       # Calculate the end weight after Phase 3
       m_3_ref = m_2_ref - ((ref_ac.TAXI_TAKEOFF_DESCENT_FUEL-fuel_used_0_2_ref)/2) #guess, that half fuel is needed for takeoff, half for descent
       mass_fraction_3_2 = m_3_ref/m_2_ref
       # Calculate the fuel weight used in Phase 3
       fuel_used_2_3_ref = m_2_ref - m_3_ref
       print(f"Fuel fraction for Take-off: {mass_fraction_3_2}")

       # Phase 3-4: Climb to cruise altitude and accelerate to cruise speed
       # Calculate the end weight after Phase 4
       m_4_ref = m_3_ref - ref_ac.CLIMB_FUEL
       mass_fraction_4_3 = m_4_ref/m_3_ref
       # Calculate the fuel weight used in Phase 4
       fuel_used_3_4_ref = m_3_ref - m_4_ref
       print(f"Fuel fraction for climb phase: {mass_fraction_4_3}")
       
       # Phase 4-5: Cruise
       # Calculate the end weight after fuel consumption for cruise
       m_5_ref = m_4_ref - ref_ac.CRUISE_FUEL
       # Placeholder values for cruise phase parameters
       cJ_cruise = airplane.SFC  # Specific fuel consumption for cruise
       v_cruise = mach2kmh(airplane.CRUISE_MACH, isa.v_sound_ft(airplane.CRUISE_ALTITUDE))  # Cruise speed in km/h at cruise altitude of 35000 ft
       c_L_cruise = 2*9.81*(m_5_ref+m_4_ref)/2/(isa.dens_ft(airplane.CRUISE_ALTITUDE)*(v_cruise/3.6)**2*airplane.WING_AREA) # First c_L assumption
       LD_cruise = airplane.calc_LD(airplane.CRUISE_ALTITUDE, c_L_cruise, airplane.CRUISE_MACH)
       R_cruise = NM2KM(acr.RANGE_NM)  # Range for cruise in nautical miles of TLARs of mission requirements
       calib_factor = 1.0278524998426 # value vor optimum range L/D # 0.98235550192448 factor for L/D = 24 # calibration factor calculated from refrence aircraft cruise fuel and breguet
       # Using Breguet's range equation to estimate the fuel fraction for cruise
       mass_fraction_5_4 = breguet(SFC = cJ_cruise, vel = v_cruise, LD = LD_cruise*calib_factor, 
                                                 range_km = R_cruise, duration_h = None, 
                                                 fuel_fraction_duration = None, fuel_fraction_range = None)

       # Calculate the fuel used during cruise
       fuel_used_4_5_ref = m_4_ref - m_5_ref
       print(f"Fuel fraction for cruise phase: {mass_fraction_5_4}, calculated with c_L: {c_L_cruise}, L/D: {LD_cruise}, v: {v_cruise}, SFC: {cJ_cruise}")
       
       # Phase 5-6: Descent
       # Calculate the end weight after fuel consumption for descent
       m_6_ref = m_5_ref - (ref_ac.TAXI_TAKEOFF_DESCENT_FUEL - fuel_used_0_2_ref - fuel_used_2_3_ref)
       mass_fraction_6_5 = m_6_ref/m_5_ref
       # Calculate the fuel used during descent
       fuel_used_5_6 = m_5_ref - m_6_ref
       print(f"Fuel fraction for descent phase: {mass_fraction_6_5}")

       # Phase 6-7: Missed approach and climb (As in aircraft design course 1 Part 2, slide 4)
       # Phase 7-8: Flight to alternate, descent
       # Phase 8-9: Loiter (holding)
       # Calculate the end weight after fuel consumption for reserves
       m_9_ref = m_6_ref - ref_ac.RESERVES 
       mass_fraction_9_6 = m_9_ref / m_6_ref
       fuel_used_6_9 = m_6_ref - m_9_ref
       # Calculate the end weight after reserves
       print(f"Fuel fraction for reserves: {mass_fraction_9_6}")

       # Calculate mission fuel fraction (Mff)
       fuel_fraction_2_9 = 1-(mass_fraction_3_2 * mass_fraction_4_3 * mass_fraction_5_4 * mass_fraction_6_5 * mass_fraction_9_6)
       print(f"Mission fuel fraction (fuel_used between 2 and 9 / MTOW): {fuel_fraction_2_9}\n")
       
       return fuel_fraction_2_9



# Calculation of the fuel weight for the mission according to the phases mentioned in Roskam Part 1 Chapter 2.4
def calculation_mission_fuel_fractions(airplanes, airplane, m_2, m_9):
    
       # Define the weights and fuel fractions for each phase

       # Phase 0-1: Engine start and warm-up.
       # Phase 1-2: Taxi
       m_0_ref = ref_ac.OWE+ref_ac.PAYLOAD+(ref_ac.CLIMB_FUEL + ref_ac.CRUISE_FUEL + ref_ac.TAXI_TAKEOFF_DESCENT_FUEL + ref_ac.RESERVES)
       #Total fuel to board is 100kg less than the sum of all fuel
       m_2_ref = ref_ac.MTOW
       mass_fraction_2_0 = m_2_ref/m_0_ref
       # Calculate the fuel weight used in Phase 0-2
       fuel_used_0_2_ref = m_0_ref - m_2_ref
       #print(f"\nFuel fraction for Engine start, warm-up and taxi: {mass_fraction_2_0}")

       # Phase 2-3: Take-off
       # Calculate the end weight after Phase 3
       m_3_ref = m_2_ref - ((ref_ac.TAXI_TAKEOFF_DESCENT_FUEL-fuel_used_0_2_ref)/2) #guess, that half fuel is needed for takeoff, half for descent
       mass_fraction_3_2 = m_3_ref/m_2_ref
       # Calculate the fuel weight used in Phase 3
       fuel_used_2_3_ref = m_2_ref - m_3_ref
       #print(f"Fuel fraction for Take-off: {mass_fraction_3_2}")

       # Phase 3-4: Climb to cruise altitude and accelerate to cruise speed
       # Calculate the end weight after Phase 4
       m_4_ref = m_3_ref - ref_ac.CLIMB_FUEL
       mass_fraction_4_3 = m_4_ref/m_3_ref
       # Calculate the fuel weight used in Phase 4
       fuel_used_3_4_ref = m_3_ref - m_4_ref
       #print(f"Fuel fraction for climb phase: {mass_fraction_4_3}")


       # Phase 4-5: Cruise
       # Calculate the end weight after fuel consumption for cruise
       m_5_ref = m_4_ref - ref_ac.CRUISE_FUEL
             

       """
       # Phase 4-5: Cruise
       # Calculate the end weight after fuel consumption for cruise
       m_5_ref = m_4_ref - ref_ac.CRUISE_FUEL
       # Placeholder values for cruise phase parameters
       cJ_cruise = airplane.SFC  # Specific fuel consumption for cruise
       v_cruise = mach2kmh(airplane.CRUISE_MACH, isa.v_sound_ft(airplane.CRUISE_ALTITUDE))  # Cruise speed in km/h at cruise altitude of 35000 ft
       c_L_cruise = 2*9.81*(m_5_ref+m_4_ref)/2/(isa.dens_ft(airplane.CRUISE_ALTITUDE)*(v_cruise/3.6)**2*airplane.WING_AREA)
       LD_cruise = airplane.calc_LD(airplane.CRUISE_ALTITUDE, c_L_cruise)
       print(c_L_cruise, LD_cruise, v_cruise)
       #LD_cruise = airplane.calc_E_opt_range(airplane.CRUISE_ALTITUDE)  # Lift-to-drag ratio for cruise
       R_cruise = NM2KM(acr.RANGE_NM)  # Range for cruise in nautical miles of TLARs of mission requirements
       calib_factor = 1.0278524998426 # value vor optimum range L/D # 0.98235550192448 factor for L/D = 24 # calibration factor calculated from refrence aircraft cruise fuel and breguet
       # Using Breguet's range equation to estimate the fuel fraction for cruise
       mass_fraction_5_4 = breguet(SFC = cJ_cruise, vel = v_cruise, LD = LD_cruise*calib_factor, 
                                                 range_km = R_cruise, duration_h = None, 
                                                 fuel_fraction_duration = None, fuel_fraction_range = None)

       
       # Calculate the fuel used during cruise
       fuel_used_4_5_ref = m_4_ref - m_5_ref
       print(f"Fuel fraction for cruise phase: {mass_fraction_5_4}")
       """

       # Phase 5-6: Descent
       # Calculate the end weight after fuel consumption for descent
       m_6_ref = m_5_ref - (ref_ac.TAXI_TAKEOFF_DESCENT_FUEL - fuel_used_0_2_ref - fuel_used_2_3_ref)
       mass_fraction_6_5 = m_6_ref/m_5_ref
       # Calculate the fuel used during descent
       fuel_used_5_6 = m_5_ref - m_6_ref
       #print(f"Fuel fraction for descent phase: {mass_fraction_6_5}")

       # Phase 6-7: Missed approach and climb (As in aircraft design course 1 Part 2, slide 4)
       # Phase 7-8: Flight to alternate, descent
       # Phase 8-9: Loiter (holding)
       # Calculate the end weight after fuel consumption for reserves
       m_9_ref = m_6_ref - ref_ac.RESERVES 
       mass_fraction_9_6 = m_9_ref / m_6_ref
       fuel_used_6_9 = m_6_ref - m_9_ref
       # Calculate the end weight after reserves
       #print(f"Fuel fraction for reserves: {mass_fraction_9_6}")

       # Phase 4-5: Cruise
       cJ_cruise = airplane.SFC  # Specific fuel consumption for cruise
       v_cruise = mach2kmh(airplane.CRUISE_MACH, isa.v_sound_ft(airplane.CRUISE_ALTITUDE))  # Cruise speed in km/h at cruise altitude of 35000 ft
       R_cruise = NM2KM(acr.RANGE_NM)  # Range for cruise in nautical miles of TLARs of mission requirements
       calib_factor = 1.0278524998426 # value vor optimum range L/D # 0.98235550192448 factor for L/D = 24 # calibration factor calculated from refrence aircraft cruise fuel and breguet
       tolerance = 0.005
       max_iterations = 100 #10000
       m_4 = m_2 * mass_fraction_3_2 * mass_fraction_4_3
       m_5 = m_9 / mass_fraction_9_6 / mass_fraction_6_5
       for iteration in range(max_iterations):                 
              c_L_cruise = 2*9.81*(m_5+m_4)/2/(isa.dens_ft(airplane.CRUISE_ALTITUDE)*(v_cruise/3.6)**2*airplane.WING_AREA)
              LD_cruise = airplane.calc_LD(airplane.CRUISE_ALTITUDE, c_L_cruise, airplane.CRUISE_MACH)
              # Using Breguet's range equation to estimate the fuel fraction for cruise
              mass_fraction_5_4 = breguet(SFC = cJ_cruise, vel = v_cruise, LD = LD_cruise*calib_factor, 
                                                        range_km = R_cruise, duration_h = None, 
                                                        fuel_fraction_duration = None, fuel_fraction_range = None)

              # Calculate the fuel used during cruise
              new_m_5 = m_4 * mass_fraction_5_4
              
              # Check for convergence using the updated criterion
              check = abs((new_m_5 - m_5)) / m_5
              if check < tolerance:
                     print(f"Iterative cruise fuel calculation converged after {iteration} iterations.")
                     break

              # Update m2 for the next iteration
              m_5 = new_m_5
       else:
              print("Iterative cruise fuel calculation did not converge.\n") 
       print(f"New fuel fraction for cruise phase after iteration: {mass_fraction_5_4}, calculated with c_L: {c_L_cruise}, L/D: {LD_cruise}, v: {v_cruise}, SFC: {cJ_cruise}")

       # Calculate mission fuel fraction (Mff)
       fuel_fraction_2_9 = 1-(mass_fraction_3_2 * mass_fraction_4_3 * mass_fraction_5_4 * mass_fraction_6_5 * mass_fraction_9_6)
       #print(f"New mission fuel fraction (fuel_2_9 / MTOW): {fuel_fraction_2_9}")
       
       return fuel_fraction_2_9


# Calculation of the fuel weight for the mission according to the phases mentioned in Roskam Part 1 Chapter 2.4
def calculation_mission_fuel_masses(airplanes, airplane, m_2, m_9 ):
    
       # Define the weights and fuel fractions for each phase

       # Phase 0-1: Engine start and warm-up.
       # Phase 1-2: Taxi
       m_0_ref = ref_ac.OWE+ref_ac.PAYLOAD+(ref_ac.CLIMB_FUEL + ref_ac.CRUISE_FUEL + ref_ac.TAXI_TAKEOFF_DESCENT_FUEL + ref_ac.RESERVES)
       #Total fuel to board is 100kg less than the sum of all fuel
       m_2_ref = ref_ac.MTOW
       mass_fraction_2_0 = m_2_ref/m_0_ref
       m_0 = m_2 / mass_fraction_2_0
       # Calculate the fuel weight used in Phase 0-2
       fuel_used_0_2 = m_0 - m_2
       #print(f"Fuel fraction for Engine start, warm-up and taxi: {mass_fraction_2_0}")
       print("Detailed fuel mass calculation:")
       print(f"Fuel used in Phase 1+2 (Engine start, warm-up and taxi): {fuel_used_0_2} kg")
       print(f"Plane weighs {m_2} kg after engine start, warm-up and taxi")

       # Phase 2-3: Take-off
       # Calculate the end weight after Phase 3
       m_3_ref = m_2_ref - ((ref_ac.TAXI_TAKEOFF_DESCENT_FUEL-fuel_used_0_2)/2) #guess, that half fuel is needed for takeoff, half for descent
       mass_fraction_3_2 = m_3_ref/m_2_ref
       m_3 = mass_fraction_3_2 * m_2
       # Calculate the fuel weight used in Phase 3
       fuel_used_2_3 = m_2 - m_3
       #print(f"Fuel fraction for Take-off: {mass_fraction_3_2}")
       print(f"Fuel used in Phase 3 (Take-off): {fuel_used_2_3} kg")
       print(f"Plane weighs {m_3} kg after take-off")

       # Phase 3-4: Climb to cruise altitude and accelerate to cruise speed
       # Calculate the end weight after Phase 4
       m_4_ref = m_3_ref - ref_ac.CLIMB_FUEL
       mass_fraction_4_3 = m_4_ref/m_3_ref
       m_4 = mass_fraction_4_3 * m_3
       # Calculate the fuel weight used in Phase 4
       fuel_used_3_4 = m_3 - m_4
       #print(f"Fuel fraction for climb phase: {mass_fraction_4_3}")
       print(f"Fuel used in Phase 4 (Climb to cruise): {fuel_used_3_4} kg")
       print(f"Plane weighs {m_4} kg after climb to cruise")

       # Prior calculations
       m_5_ref = m_4_ref - ref_ac.CRUISE_FUEL
       m_6_ref = m_5_ref - (ref_ac.TAXI_TAKEOFF_DESCENT_FUEL - fuel_used_0_2 - fuel_used_2_3)
       mass_fraction_6_5 = m_6_ref/m_5_ref
       m_9_ref = m_6_ref - ref_ac.RESERVES
       mass_fraction_9_6 = m_9_ref / m_6_ref
       m_5 = m_9 / mass_fraction_6_5 / mass_fraction_9_6
       # Phase 4-5: Cruise
       # Calculate the fuel used during cruise
       fuel_used_4_5 = m_4 - m_5
       mass_fraction_5_4 = m_5_ref / m_4_ref
       #print(f"Fuel fraction for cruise phase: {mass_fraction_5_4}")
       print(f"Fuel used during the cruise: {fuel_used_4_5} kg")
       print(f"Plane weighs {m_5} kg after cruise")

       # Phase 5-6: Descent
       # Calculate the end weight after fuel consumption for descent
       m_6 = mass_fraction_6_5 * m_5
       # Calculate the fuel used during descent
       fuel_used_5_6 = m_5 - m_6
       #print(f"Fuel fraction for descent phase: {mass_fraction_6_5}")
       print(f"Fuel used during the descent: {fuel_used_5_6} kg")
       print(f"Plane weighs {m_6} kg after descent")

       # Phase 6-7: Missed approach and climb (As in aircraft design course 1 Part 2, slide 4)
       # Phase 7-8: Flight to alternate, descent
       # Phase 8-9: Loiter (holding)
       # Calculate the end weight after fuel consumption for reserves
       m_9 = mass_fraction_9_6 * m_6
       fuel_used_6_9 = m_6 - m_9
       # Calculate the end weight after reserves
       #print(f"Fuel fraction for reserves: {mass_fraction_9_6}")
       print(f"Fuel used during reserves: {fuel_used_6_9} kg")
       print(f"Plane weighs {m_9} kg after reserves")

       # Total mission fuel weight
       W_F = fuel_used_0_2 + fuel_used_2_3 + fuel_used_3_4 + fuel_used_4_5 + fuel_used_5_6 + fuel_used_6_9
       print(f"Total fuel weight: {W_F} kg")

       # Store masses in airplane class
       airplane.m_0 = m_0
       #airplane.m_1 = m_1
       airplane.m_2 = m_2
       airplane.m_3 = m_3
       airplane.m_4 = m_4
       airplane.m_5 = m_5
       airplane.m_6 = m_6
       #airplane.m_7 = m_7
       #airplane.m_8 = m_8
       airplane.m_9 = m_9

       airplane.MLW = m_9 + 0.32530120481928*(fuel_used_2_3 + fuel_used_3_4 + fuel_used_4_5 + fuel_used_5_6 + fuel_used_6_9)   # Maximum Landing Weight

       airplane.CLIMB_FUEL = fuel_used_3_4  # kg
       airplane.CRUISE_FUEL = fuel_used_4_5  # kg
       airplane.TAXI_TAKEOFF_DESCENT_FUEL = fuel_used_0_2 + fuel_used_2_3 + fuel_used_5_6  # kg
       airplane.BLOCK_FUEL= fuel_used_0_2 + fuel_used_2_3 + fuel_used_3_4 + fuel_used_4_5 + fuel_used_5_6 # kg
       airplane.RESERVES = fuel_used_6_9  # kg
       airplane.TOTAL_FUEL_TO_BOARD = fuel_used_0_2 + fuel_used_2_3 + fuel_used_3_4 + fuel_used_4_5 + fuel_used_5_6 + fuel_used_6_9 # kg


       # Step Climb calculation
       # Defining required values
       F_FmaxH = [1/0.26, 1/0.24, 1/0.22, 1/0.2, 1/0.18] # from Aircraft Design I slides part 2 p.44, for 31000ft, for 33000ft, for 35000ft, for 37000ft, for 39000ft
       altitudes = [31000, 33000, 35000, 37000, 39000] # cruise altitudes
       v_V = 2.5 # from Aircraft Design I slides part 2 p.47, minimum available vertical speed at cruise altitude  
       
       m4s = []
       for i in range(0,5): # iterating trough different cruise altitudes
              Cruise_Speed = airplane.CRUISE_MACH * isa.v_sound_ft(altitudes[i])
              v_H = Cruise_Speed*0.8 # from "Aircraft_Design_Process_2324" p.30, horizontal speed at cruise altitude
              epsilon = 1 / airplane.calc_E_opt_endurance(altitudes[i], Mach = airplane.CRUISE_MACH*0.8)
              # Equation of Service Ceiling calculates the maximum mass that can be carried by the engines to this cruise altitude 
              m4_i = 2*klbf2N(airplane.REFERENCE_TAKEOFF_THRUST_PER_ENGINE_KLBF)/9.81/ F_FmaxH[i]/ ((v_V / v_H) + epsilon)
              m4s.append(m4_i)

       #print(m4s)

       # Determination of Initial Cruise Altitude
       j_start = 0
       for i in range(0,4):
              if i == 0 and m_4 > m4s[i]: #m4 is actual mass at cruise start. m4s are the masses, which can be carried up to the corresponding altitude by the engines
                     exit("\nInitial cruise altitude not reached!")
              else:
                     if m_4 > m4s[i]:
                            j_start-=1
                            break
              j_start+=1
       print("\nInitial Cruise Altitude:", altitudes[j_start])

       # Determination of Last Cruise Altitude
       j_end = -1
       for i in range(0,4):
              j_end+=1
              if m_5 > m4s[i]:
                     break
       #print(j_start, j_end)
       print("Last Cruise Altitude:", altitudes[j_end])  
       
       range_km_sum = 0
       duration_h_sum = 0
       # Calculation of cruise, separated for each cruise altitude
       for j in range (j_start,j_end+1):
              # Calculate the start mass for each cruise section
              if j == j_start:
                     m4_alt = m_4
              else:
                     m4_alt = m4s[j]
              # Calculate the end mass for each cruise section
              if j == j_end:
                     m5_alt = m_5
              else:       
                     m5_alt = m4s[j+1]
              # Placeholder values for cruise phase parameters
              cJ_cruise = airplane.calc_SFC(altitudes[j], airplane.CRUISE_MACH, climb_cruise_descent = 5)  # Specific fuel consumption for cruise
              v_cruise = mach2kmh(airplane.CRUISE_MACH, isa.v_sound_ft(altitudes[j]))  # Cruise speed in km/h at cruise altitude of 35000 ft
              c_L_cruise = 2*9.81*(m5_alt+m4_alt)/2/(isa.dens_ft(altitudes[j])*(v_cruise/3.6)**2*airplane.WING_AREA) # First c_L assumption
              LD_cruise = airplane.calc_LD(altitudes[j], c_L_cruise, airplane.CRUISE_MACH)
              calib_factor = 1.0278524998426 # value vor optimum range L/D # 0.98235550192448 factor for L/D = 24 # calibration factor calculated from refrence aircraft cruise fuel and breguet
              # Using Breguet's range equation to estimate the range
              range_km = breguet(SFC = cJ_cruise, vel = v_cruise, LD = LD_cruise*calib_factor, 
                                                        range_km = None, duration_h = None, 
                                                        fuel_fraction_duration = None, fuel_fraction_range = m5_alt/m4_alt)
              duration_h = breguet(SFC = cJ_cruise, vel = v_cruise, LD = LD_cruise*calib_factor, 
                                                        range_km = None, duration_h = None, 
                                                        fuel_fraction_duration = m5_alt/m4_alt, fuel_fraction_range = None)
              range_km_sum += range_km
              duration_h_sum += duration_h
              print(f"Cruise altitude: {altitudes[j]} ft, Start Mass: {m4_alt} kg, End Mass: {m5_alt} kg, Range: {range_km} km, Duration: {duration_h} h")
       print(f"Total Range: {range_km_sum} km, Total Duration: {duration_h_sum}\n")


def payload_range_plot(airplane, spp):
       # get masses from new designed aircraft after iteration has converged
       m_0 = airplane.m_0
       # m_1 = airplane.m_1
       m_2 = airplane.m_2
       m_3 = airplane.m_3
       m_4 = airplane.m_4
       m_5 = airplane.m_5
       m_6 = airplane.m_6
       # m_7 = airplane.m_7
       # m_8 = airplane.m_8
       m_9 = airplane.m_9

       # Calculation of fuel fractions for new designed aircraft. All fuel fractions assumed to stay similar - except for cruise phase
       mass_fraction_2_0 = m_2 / m_0
       mass_fraction_3_2 = m_3 / m_2
       mass_fraction_4_3 = m_4 / m_3
       #mass_fraction_5_4 = m_5 / m_4
       mass_fraction_6_5 = m_6 / m_5
       mass_fraction_9_6 = m_9 / m_6

       # Calculation of Payload range plot. m_2 = TOW
       ranges_km = [0, 0, 0, 0]
       ranges_NM = [0, 0, 0, 0]
       m_4_s = [0, 0, 0, 0]
       m_5_s = [0, 0, 0, 0]
       cruise_fuels = [0, 0, 0, 0]
       #total_fuel_mass = [0, m_0-airplane.OWE-acr.MAX_STRUCTURAL_PAYLOAD, m_0-airplane.OWE-spp, m_0-airplane.OWE-spp]
       block_fuel_mass = [0, m_2-airplane.OWE-acr.MAX_STRUCTURAL_PAYLOAD, m_2-airplane.OWE-spp, m_2-airplane.OWE-spp]
       #m_0_s = [airplane.OWE+acr.MAX_STRUCTURAL_PAYLOAD, m_0, m_0, m_0-spp]
       tow_s = [airplane.OWE+acr.MAX_STRUCTURAL_PAYLOAD, m_2, m_2, m_2-spp]
       #payload = [m_0_s[0]-total_fuel_mass[0]-airplane.OWE, m_0_s[1]-total_fuel_mass[1]-airplane.OWE, m_0_s[2]-total_fuel_mass[2]-airplane.OWE, m_0_s[3]-total_fuel_mass[3]-airplane.OWE]
       payloads = [tow_s[0]-block_fuel_mass[0]-airplane.OWE, tow_s[1]-block_fuel_mass[1]-airplane.OWE, tow_s[2]-block_fuel_mass[2]-airplane.OWE, tow_s[3]-block_fuel_mass[3]-airplane.OWE]
       for i in range (0,4):
              #m_4_s[i] = m_0_s[i] * mass_fraction_2_0 * mass_fraction_3_2 * mass_fraction_4_3
              #m_5_s[i] = (airplane.OWE + payload[i]) / mass_fraction_9_6 / mass_fraction_6_5
              m_4_s[i] = tow_s[i] * mass_fraction_3_2 * mass_fraction_4_3
              m_5_s[i] = (airplane.OWE + payloads[i]) / mass_fraction_9_6 / mass_fraction_6_5
              cruise_fuels[i] = m_4_s[i] - m_5_s[i]
              # Breguet
              # Placeholder values for cruise phase parameters
              cJ_cruise = airplane.calc_SFC(35000, airplane.CRUISE_MACH, climb_cruise_descent = 5)  # Specific fuel consumption for cruise
              v_cruise = mach2kmh(airplane.CRUISE_MACH, isa.v_sound_ft(35000))  # Cruise speed in km/h at cruise altitude of 35000 ft
              c_L_cruise = 2*9.81*(m_5_s[i]+m_4_s[i])/2/(isa.dens_ft(35000)*(v_cruise/3.6)**2*airplane.WING_AREA) # First c_L assumption
              LD_cruise = airplane.calc_LD(35000, c_L_cruise, airplane.CRUISE_MACH)
              calib_factor = 1.0507451071023 #1.0278524998426  This factor is adapted to reach the correct range = 10500NM with SPP
              # Using Breguet's range equation to estimate the range
              ranges_km[i] = breguet(SFC = cJ_cruise, vel = v_cruise, LD = LD_cruise*calib_factor, 
                                                        range_km = None, duration_h = None, 
                                                        fuel_fraction_duration = None, fuel_fraction_range = m_5_s[i]/m_4_s[i])
              ranges_NM[i] = KM2NM(ranges_km[i])
       ranges_NM[0] = 0 # Reset Value in order to delete negative range (due to reserves at block fuel = 0)
       #print(m_4_s, m_5_s, cruise_fuels, ranges_km, ranges_NM)

       plt.plot(ranges_NM, payloads)
       plt.xlabel(r'Range [NM]')
       plt.ylabel(r'Payload [kg]')
       plt.xlim(0,12000)
       plt.ylim(0,52000)
       plt.minorticks_on()
       plt.grid(visible=True, which='major', linestyle='-')
       plt.grid(visible=True, which='minor', linestyle='--')
       plt.show()



