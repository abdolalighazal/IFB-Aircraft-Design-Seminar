import numpy as np
import math
import matplotlib.pyplot as plt
import Initial_MTOM_estimation_and_iteration as MTOM
import international_standard_atmosphere as isa
import unit_conversion as uc
import aircraft_constants_and_requirements as acr


def Sizing_Diagram(airplane):
    # Required values
    g = 9.81  # [m/s^2]

    m0 = airplane.m_2
    m3 = airplane.m_3
    m4 = airplane.m_4
    m5 = airplane.m_5
    m9 = airplane.m_9
    mlw = airplane.MLW
    mClimb = (m3 + m4) / 2
    mCruise = (m4 + m5) / 2
    m0_mCruise = m0 / mCruise
    m3_m0 = m3 / m0
    m4_m0 = m4 / m0
    mLandingMax_m0 = airplane.MLW / m0

    # ---------------Stall Behaviour---------------
    """Probably not needed: We do not have a minimum stall speed, only minimum reference landing speed."""
    # Defining required values
    V_Stall = uc.knot2ms(120)  # Check Station
    cl_max = airplane.CLMAX_FULL_FLAPS_SLATS  # Check Station

    # Equation of Stall Behaviour
    m0_S = cl_max * (isa.dens_ft(0) / (2 * g)) * (V_Stall ** 2)

    # plotting
    #plt.axvline(x=m0_S, color='red', linestyle='-', label='Stall Behaviour')

    # ---------------Take-off Field Length---------------
    # Defining required values
    cl_max_TO = airplane.CLMAX_TO  # Cl_max_TO = 0.6 ... 0.8 * cl_max
    # S_TO = math.sqrt((m0*g)/(cl_max_TO*isa.dens_ft(0)*S/2)) # S(Wing Area)=?
    S_TOFL = acr.TOFL_M  # S_TOFL = 1.15*S_TO #Based on Aviation Guidelines # Check Station
    K_TO = 2.45  # 2 Engines
    Sigma = isa.dens_ft(0) / isa.dens_ft(0)

    # Equation of Take-off Field Length
    m0_S = np.linspace(0, 2000, 100)
    F_m0g = ((K_TO * m0_S) / (cl_max_TO * Sigma * S_TOFL))

    # plotting
    plt.plot(m0_S, F_m0g, color='blue', label='Take-Off Field Length')

    # ---------------Climb Gradient---------------
    """Also the value with gear extracted should be calculated. gama_min_OEI = 2.4%"""
    # Defining required values
    n_e = 2
    #epsilon = 1 / airplane.calc_E_take_off_gear_extracted()
    #gama_min_OEI = 0  # [%] for two engines and LGs are out

    epsilon = 1 / airplane.calc_E_take_off_gear_retracted()
    gama_min_OEI = 2.4  # [%] for two engines and LGs are out

    # Equation of Climb Gradient
    F_m0g = m3_m0 * (n_e / (n_e - 1)) * (gama_min_OEI / 100 + epsilon)

    # plotting
    plt.axhline(y=F_m0g, color='green', linestyle='-', label='Climb Gradient')

    # ---------------Cruise Speed---------------
    """Calulated for Initial Cruise Altitude = 31000ft"""
    inital_cruise_altitude = acr.ICA #ft
    # Defining required values
    F_Fcr = 1/0.26 # from Aircraft Design I slides part 2 p.44, for 31000ft
    Cruise_Speed = airplane.CRUISE_MACH * isa.v_sound_ft(inital_cruise_altitude)
    q = 0.5 * isa.dens_ft(inital_cruise_altitude) * Cruise_Speed ** 2
    e = airplane.calc_Oswald(altitude=None, Mach=airplane.CRUISE_MACH, speed=None)
    cd0 = airplane.calc_c_D0(altitude=inital_cruise_altitude, Mach=airplane.CRUISE_MACH, speed=None)
    AR = airplane.WING_ASPECT_RATIO

    # Equation of Cruise Speed
    m0_S = np.linspace(0.0001, 2000, 100)
    F_m0g = F_Fcr * ((cd0 * q) / (m0_S * g) + ((m0_S * g) / (q * 3.14 * AR * e)) * (m4_m0 ** 2))

    # plotting
    plt.plot(m0_S, F_m0g, color='cyan', label='Cruise Speed')

    # --------------Service Ceiling--------------
    """Calulated for Initial Cruise Altitude = 31000ft"""
    # Defining required values
    F_FmaxH = 1/0.26 # from Aircraft Design I slides part 2 p.44, for 31000ft
    v_V = 1.5 # from Aircraft Design I slides part 2 p.47
    v_H = Cruise_Speed*0.8 # from "Aircraft_Design_Process_2324" p.30
    epsilon = 1 / airplane.calc_E_opt_endurance(31000, Mach = airplane.CRUISE_MACH)
    # Equation of Service Ceiling
    F_m0g = F_FmaxH * m4_m0 * ((v_V / v_H) + epsilon)

    # plotting
    plt.axhline(y=F_m0g, color='magenta', linestyle='-', label='Service Ceiling')

    # --------------Optimum Cruise--------------
    """Calulated for Initial Cruise Altitude = 31000ft"""
    # Defining required values
    Cruise_Speed = airplane.CRUISE_MACH * isa.v_sound_ft(inital_cruise_altitude)
    q = 0.5 * isa.dens_ft(inital_cruise_altitude) * Cruise_Speed ** 2
    c_L_star = 0.5 # for higher c_L values the calulated polar is not correct, due to the high drag increase there. math.sqrt(airplane.calc_c_D0(mean_cruise_altitude, airplane.CRUISE_MACH)/airplane.calc_k(mean_cruise_altitude, airplane.CRUISE_MACH)/3)
    # Equation of Optimum Cruise
    m0_S = (1/m4_m0) * q/g*c_L_star
    #plt.axvline(x=m0_S, color='black', linestyle='--', label='Optimum Cruise')

    # --------------Approach Speed--------------
    # Defining required values
    V_Approach = uc.knot2ms(airplane.REFERENCE_LANDING_SPEED_KTS) #1.23 * V_Stall
    cl_max_L = airplane.CLMAX_FULL_FLAPS_SLATS

    # Equation of Approach Speed
    m0_S = ((V_Approach ** 2) * isa.dens_m(0) * cl_max_L) / ((1.23 ** 2) * 2 * g * mLandingMax_m0)

    # plotting
    plt.axvline(x=m0_S, color='purple', linestyle='-', label='Approach Speed')

    # --------------Landing Distance--------------
    # Defining required values
    # S_Landing =
    # S_Landing_CS25 = S_Landing * 1.67
    S_Landing_CS25 = acr.TOFL_M
    S_a = 305
    A = 0.66  # with thrust reversal

    # Equation of Landing Distance
    m0_S = (mLandingMax_m0 * ((S_Landing_CS25 / 1.67) - S_a) * Sigma * cl_max_L) / (0.51 * A * g)

    # plotting
    plt.axvline(x=m0_S, color='orange', linestyle='-', label='Landing Distance')

    # Position of Airplane in diagram
    m0_S = m0/airplane.WING_AREA
    F_m0g = 2*uc.klbf2N(airplane.REFERENCE_TAKEOFF_THRUST_PER_ENGINE_KLBF)/(m0*g)
    plt.plot(m0_S, F_m0g,'ko', label='Airplane')

    # Plot Settings
    plt.title('Sizing Diagram')
    plt.xlabel(r'$\frac{m_0}{S}$', fontsize=15)
    plt.ylabel(r'$\frac{F}{m_0g}$', rotation=0, labelpad=15, fontsize=15)
    plt.xlim(0, 1000)
    plt.ylim(0, 0.4)
    plt.legend(loc ='upper left', framealpha= 1)
    plt.grid(True)
    plt.show()
