import math
import aircraft_constants_and_requirements as acr
import reference_aircraft_data as ref_ac
from mission_fuel_weight_new import *
from mass_iteration import *
import airplane_configurations as config
from Sizing_Diagram import *
from Initial_MTOM_estimation_and_iteration import *
from output import *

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
        create_csv_output(airplanes)
        Sizing_Diagram(airplanes[1])
    except ValueError as e:
        print(e)


# Run the main function
if __name__ == "__main__":
    main()