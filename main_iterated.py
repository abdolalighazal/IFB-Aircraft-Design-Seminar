import math
import aircraft_constants_and_requirements as acr
import reference_aircraft_data as ref_ac
import weight_balance as wb
from mission_fuel_weight_new import *
from mass_iteration import *
import airplane_configurations as config
import airplane_configurations_iterated as config_spans
from Sizing_Diagram import *
from Initial_MTOM_estimation_and_iteration import *
from output import *
import aerodynamics as aero
import DOC

def calc_wing_volume(airplane):
    tank_chord = 0.5 # how long is the length of tank/chord length
    volume_rectangle = (airplane.WING_THICK_1 * airplane.WING_CHORD_ROOT**2 + airplane.WING_THICK_2 * airplane.WING_CHORD_ROOT**2)/2 * tank_chord * airplane.FUS_WIDTH/2
    volume_inner_trapezoid = (airplane.WING_THICK_2 * airplane.WING_CHORD_ROOT**2 + airplane.WING_THICK_3 * airplane.WING_CHORD_KINK**2)/2 * tank_chord * (airplane.WING_y_KINK-airplane.FUS_WIDTH/2)
    volume_outer_trapezoid = (airplane.WING_THICK_3 * airplane.WING_CHORD_KINK**2 + airplane.WING_THICK_4 * airplane.WING_CHORD_TIP**2)/2 * tank_chord * (airplane.WING_SPAN/2-airplane.WING_y_KINK)
    wing_volume = (volume_rectangle + volume_inner_trapezoid + volume_outer_trapezoid) * 2
    return wing_volume

# Main function to run the calculations
def main():
    try:
        # Step 0: Initialise airplanes
        airplanes = config_spans.initialise_airplanes()
        for airplane in airplanes:
            print("\n\n\nAircraft: "+ airplane.name)
           

            #wing_area_new = 100
            max_iterations= 20
            tolerance = 0.0001
            for iteration in range(max_iterations):
                # Step 0.1: Recalculate masses, geometry and aerodynamics for each airplane
                #if airplane != airplanes[0]: #Do not recalculate reference aircraft
                airplane.recalculate()
                #else:
                #airplanes[0] = ref_ac

                # Step 1: Calculate mission payload weight W_PL
                W_PL = calculate_W_PL()
                # Step 2: Guess a likely W_TO_guess
                W_TO_guess = airplane.MTOW
            
                # Step 3: Determine the mission fuel weight W_F
                fuel_fraction = calculation_initial_fuel_fractions(airplanes, airplane)
                m_2, m_L = iterative_mass_calculation(airplane, airplanes, fuel_fraction, m_2=W_TO_guess, m_P=0, m_N=W_PL)
                calculation_mission_fuel_masses(airplanes, airplane, m_2, m_L+W_PL)

                # Wing Area Calculation
                g = 9.81
                S_Landing_CS25 = acr.TOFL_M
                S_a = 305
                A = 0.66  # with thrust reversal
                mLandingMax_m0 = airplane.MLW / airplane.MTOW
                print("MLW:", airplane.MLW, "MTOM:", airplane.MTOW)
                Sigma = isa.dens_ft(0) / isa.dens_ft(0)
                # Equation of Landing Distance
                m0_S_landing_distance = (mLandingMax_m0 * ((S_Landing_CS25 / 1.67) - S_a) * Sigma * airplane.CLMAX_FULL_FLAPS_SLATS) / (0.51 * A * g)

                # Approach Speed
                V_Approach = uc.knot2ms(acr.APPROACH_SPEED_KTS)
                # Equation of Approach Speed
                m0_S = ((V_Approach ** 2) * isa.dens_m(0) * airplane.CLMAX_FULL_FLAPS_SLATS) / ((1.23 ** 2) * 2 * g * mLandingMax_m0)

                if m0_S > m0_S_landing_distance:
                    m0_S = m0_S_landing_distance
                k = 0.1
                wing_area_new = (airplane.MTOW / m0_S)*k+airplane.WING_AREA*(1-k)

                # Thrust calculation
                S_TOFL = acr.TOFL_M
                K_TO = 2.45  # 2 Engines
                # Equation of Take-off Field Length
                F_m0g = ((K_TO * m0_S) / (airplane.CLMAX_TO * Sigma * S_TOFL))
                
                thrust_new = (F_m0g * airplane.MTOW * g/4.44822162/1000/2)*k+airplane.REFERENCE_TAKEOFF_THRUST_PER_ENGINE_KLBF*(1-k)

                #print(calc_wing_volume(airplane), airplane.TOTAL_FUEL_TO_BOARD/1000/0.75)
                # check, if fuel fits inside the wing
                #if calc_wing_volume(airplane) < airplane.TOTAL_FUEL_TO_BOARD/1000/0.75:
                if airplane.TOTAL_FUEL_TO_BOARD/wing_area_new > 125200/490.6:  #108330/456.96:
                    #print("Volume:", wing_area_new, airplane.WING_AREA)
                    wing_area_new = airplane.WING_AREA
                    m0_S = airplane.MTOW / wing_area_new
                    F_m0g = ((K_TO * m0_S) / (airplane.CLMAX_TO * Sigma * S_TOFL))
                    thrust_new = ((F_m0g * airplane.MTOW * g/4.44822162/1000/2))
                    
                if airplane.WING_SPAN**2/wing_area_new > 9.9877700774562:
                    #print("Aspect Ratio:", wing_area_new, airplane.WING_AREA)
                    wing_area_new = airplane.WING_SPAN**2 / 9.9877700774562
                    m0_S = airplane.MTOW / wing_area_new
                    F_m0g = ((K_TO * m0_S) / (airplane.CLMAX_TO * Sigma * S_TOFL))
                    thrust_new = ((F_m0g * airplane.MTOW * g/4.44822162/1000/2))

                print("Sizing Chart-iteration:", iteration," New take-off mass:", airplane.MTOW, " New Wing Area:", wing_area_new, " New Thrust per Engine:", thrust_new, "\n")                                                                                      
                print("Wing Area: ", airplane.WING_AREA, "New Wing Area: ", wing_area_new)
                # Check for convergence using the updated criterion
                check = abs((wing_area_new - airplane.WING_AREA))/490
                if check < tolerance:
                    print(f"Sizing Chart Iteration converged after {iteration + 1} iterations.\n")
                    airplane.WING_AREA = wing_area_new
                    airplane.REFERENCE_TAKEOFF_THRUST_PER_ENGINE_KLBF = thrust_new
                    break

                # Update m2 for the next iteration
                airplane.WING_AREA = wing_area_new
                airplane.REFERENCE_TAKEOFF_THRUST_PER_ENGINE_KLBF = thrust_new

            else:
                print("Did not converge.\n")
  
        #print("L/D:", airplanes[0].calc_LD_plot(0, 1.22, 0.2))
        create_csv_output(airplanes)
        Sizing_Diagram(airplanes[1])
        #print("Polars:")
        #aero.polar_plot(airplanes)
        DOC.DOC(airplanes[1].BLOCK_FUEL, airplanes[1].MTOW, uc.NM2KM(acr.RANGE_NM), W_PL, airplanes[1].OWE/1000, uc.lb2kg(airplanes[1].REFERENCE_TAKEOFF_THRUST_PER_ENGINE_KLBF)/1000)
        wb.calculate_weights_and_balance(airplanes[1])
        payload_range_plot(airplanes[1], W_PL)
        wb.plot_loading_digram(airplanes[1])
    except ValueError as e:
        print(e)


# Run the main function
if __name__ == "__main__":
    main()