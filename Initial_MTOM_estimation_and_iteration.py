import math
import aircraft_constants_and_requirements as acr
import reference_aircraft_data as ref_ac
from mission_fuel_weight_new import *
from mass_iteration import *
import airplane_configurations as config


# Step process to calculate MTOM according to Roskam Aviation and Engineering Corporation Rt4. Box 274,
# Part 1 PRELIMINARY SIZING OF AIRPLANES 
# We are focusing on "Transport Jets"

# For Step 1: Calculate mission payload weight W_PL (according to Roskam Part 1 Chapter 2.2)
def calculate_W_PL():
    pax_payload = acr.NUM_PAX * acr.PAX_WEIGHT  # Number of passengers * weight per passenger including luggage/baggages
    W_PL = pax_payload + acr.VIP_WEIGHT + acr.CARGO_WEIGHT  # passenger payload + VIP payload + additional cargo payload
    # Notice: crew weight won't be included in the payload weight since it is considered as part of the operating weight
    if W_PL > acr.MAX_STRUCTURAL_PAYLOAD:
        raise ValueError("Total payload exceeds the maximum structural payload.")
    return W_PL


# Calculate Cargo Volume and Mass
def calculate_cargo_requirements():
    total_cargo_volume = acr.CARGO_VOLUME_REQUIRED / acr.CARGO_FILL_RATE
    total_cargo_mass = (acr.VIP_CABIN_WEIGHT + acr.CARGO_WEIGHT) / acr.CARGO_FILL_RATE
    if total_cargo_mass > acr.MAX_CONTAINER_MASS:
        raise ValueError("Cargo mass exceeds the maximum container mass limit.")
    return total_cargo_volume, total_cargo_mass


# Step 3: Calculate Range with Reserves
def calculate_range_with_reserves():
    contingency_fuel = acr.RANGE_WITH_SPP * acr.CONTINGENCY_PERCENT
    # Convert reserve time to hours by dividing by 60
    reserve_fuel = (acr.RESERVE_TIME_MIN / 60) * acr.CRUISE_SPEED_MA
    total_range = acr.RANGE_WITH_SPP + acr.RESERVE_DIVERSION_NM + contingency_fuel + reserve_fuel
    return total_range


# Step 4: Calculate Take-Off Field Length (TOFL)
def calculate_tofl():
    # This is a placeholder function as actual TOFL calculation would require detailed aircraft performance data
    tofl = acr.TOFL_M
    return tofl


# Step 5: Check Aircraft Performance Requirements
def check_performance_requirements():
    if acr.CRUISE_SPEED_MA < 0.82:
        raise ValueError("Cruise speed does not meet the minimum requirement.")
    if acr.APPROACH_SPEED_KTS > 150:
        raise ValueError("Approach speed exceeds the maximum requirement.")
    if acr.WING_SPAN_M > 80:
        raise ValueError("Wing span exceeds the maximum requirement at the gate.")
    return "All performance requirements met."


# Main function to run the calculations
def main():
    try:
        # Step 0: Initialise airplanes
        airplanes = config.initialise_airplanes()
        for airplane in airplanes:
            print("\n\n\nAircraft: "+ airplane.name)
            # Step 0.1: Recalculate masses, geometry and aerodynamics for each airplane
            #if airplane != airplanes[0]: #Do not recalculate reference aircraft
            airplane.recalculate()
            # Step 1: Calculate mission payload weight W_PL
            W_PL = calculate_W_PL()
            # Step 2: Guess a likely W_TO_guess
            W_TO_guess = airplanes[0].MTOW
            # Step 3: Determine the mission fuel weight W_F
            fuel_fraction = calculation_initial_fuel_fractions(airplanes, airplane)
            #print(f"Mission fuel weight (W_F) (after takeoff): {m_2*fuel_fraction_2_9} kg")
            m_2, m_L = iterative_mass_calculation(airplane, airplanes, fuel_fraction, m_2=W_TO_guess, m_P=0, m_N=W_PL)
            #print(
            #    f"First guess of Takeoff Weight is {W_TO_guess}, \nafter mission fuel calc fuel fraction is {fuel_fraction_2_9} \
            #    \nand iterative calculation set takeoff weight to {m_2}, and empty weight to {m_L}.")
            calculation_mission_fuel_masses(airplanes, airplane, m_2, m_L+W_PL)

            #cargo_volume, cargo_mass = calculate_cargo_requirements()
            #total_range = calculate_range_with_reserves()
            #tofl = calculate_tofl()
            #performance_check = check_performance_requirements()

            print(f"\nMission payload weight (W_PL): {W_PL} kg")
            #print(f"Total Cargo Volume Required: {cargo_volume:.2f} m^3")
            #print(f"Total Cargo Mass: {cargo_mass:.2f} kg")
            #print(f"Total Range with Reserves: {total_range:.2f} nm")
            #print(f"Take-Off Field Length (TOFL): {tofl} m")
            #print(performance_check)
    except ValueError as e:
        print(e)
    return m_2

# Run the main function
if __name__ == "__main__":
    main()

# def Breguet_E_to_R(Flight_Duration, C_TL, L_Over_D, Speed):  # Calculating flight range from flight duration
#     Mass_Ratio = 1 / math.exp(Flight_Duration * C_TL / L_Over_D)
#     Range = (Speed / C_TL) * L_Over_D * math.log(1 / Mass_Ratio)
#     return Range


# # Defining Gliding Ratio
# # Gliding Ratio = L/D = cL/cD = Delta_S(Horizontal Distance)/Delta_H(Vertical Distance)
# L_Over_D_Cruise = 17  # Assumption: An average from the statistics (It can be between 13-19 - TL Transport Airplane)
# L_Over_D_Loiter = 18  # Assumption: An average from the statistics (It can be between 15-20 - TL Transport Airplane)

# # Defining Specific Fuel Consumption (SFC - C_TL) [(lb/h)/lbf]
# C_TL_Cruise = 0.5  # Assumption: From the statistics (TL Transport Airplane)
# C_TL_Loiter = 0.4  # Assumption: From the statistics (TL Transport Airplane)

# # Range Requirements [NM]
# Range_Required = 10500  # [NM] - with SSP (Standard Passenger Payload)
# Fuel_Contingency = 0.03  # For additional en-route fuel consumption caused by wind, routing changes or ATM
# Range_Further_Reserves = 200  # [NM] Diversion
# Holding_Duration = 30*60  # [s]
# Holding_Speed =  # [m/s]
# Holding_Range = (Breguet_E_to_R(Holding_Duration, C_TL_Loiter/3600, L_Over_D_Loiter, Holding_Speed))/1852  # [NM] Should be calculated by Breguet
# Design_Range = (Range_Required * (1 + Fuel_Contingency)) + Range_Further_Reserves + Holding_Range

# # Mass Ratios
# m1_Over_m0 = 0.99  # m1/m0:  Engine Start, Warm-Up
# m2_Over_m1 = 0.99  # m2/m1:  Taxi
# m3_Over_m2 = 0.995  # m3/m2:  Take-Off
# m4_Over_m3 = 0.98  # m4/m3:  Climb
# m5_Over_m4 = 1  # m5/m4:  Cruise (Breguet)
# m6_Over_m5 = 0.99  # m6/m5:  Descent
# m7_Over_m6 = 0.988  # m7/m6:  Missed approach and climb
# m8_Over_m7 = 1  # m8/m7:  Flight to alternate, Descent (Breguet) -> Assuming that it is equal to m5/m4
# m9_Over_m8 = 1  # m9/m8:  Loiter - Final Reserve Fuel (Breguet)
# m10_Over_m9 = 0.995  # m10/m9: Landing, Taxi, Shut-Down

# Mass_Ratios = [m1_Over_m0,
#                m2_Over_m1,
#                m3_Over_m2,
#                m4_Over_m3,
#                m5_Over_m4,
#                m6_Over_m5,
#                m7_Over_m6,
#                m8_Over_m7,
#                m9_Over_m8,
#                m10_Over_m9]


# def Mass_Fraction(i):  # Calculating the 'Mass Fraction' for each mission
#     global Mass_Ratios

#     Mass_Fraction = 1

#     for Mass_Ratio in Mass_Ratios[0:i]:
#         Mass_Fraction *= Mass_Ratio

#     return Mass_Fraction


# # Calculating the 'Fuel Fraction'
# Fuel_Fraction = 1 - Mass_Fraction(10)

# # Masses
# MPL = 50000  # [kg] Max Structural Payload
# SPP_Payload = (100*100) + (4.5*1000) + (10*1000)  # [kg] 100Pax, 100kg per Pax (incl. Luggage) + Government S-Class 4,5t +10t cargo

# M0 = 0  # MTOM as a Starter of the loop
# A = 1.02; C = 0.06; D = 1  # Empty Weight Fraction Coefficients (TL-Transport Airplane)
# ML_Over_M0 = A * ((M0 / 0.4536) ** C) * D
# M0_Prime = (MPL + SPP_Payload) / (1 - Fuel_Fraction - ML_Over_M0)

# while abs(M0 - M0_Prime)/M0 >= 0.005:
#     M0 = M0_Prime
#     ML_Over_M0 = A * ((M0 / 0.4536) ** C) * D
#     M0_Prime = (MPL + SPP_Payload) / (1 - Fuel_Fraction - ML_Over_M0)

# MTOM = M0_Prime  # MTOM is calculated
