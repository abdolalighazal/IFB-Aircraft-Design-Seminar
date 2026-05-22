import math
import numpy as np
import international_standard_atmosphere as isa

class airplane:
    def __init__(self, name):
        self.name = name
        # Reference Aircraft
        # Reference Aircraft Mass Information [kg]
        self.MTOW = 279000  # Maximum Takeoff Weight
        self.MLW = 195000   # Maximum Landing Weight
        self.MZFW = 180000  # Maximum Zero Fuel Weight

        # Weight Breakdown [kg]
        self.STRUCTURE_WEIGHT = 78000
        self.EQUIPPED_ENGINES_WEIGHT = 20000  # Engines + Nacelle
        self.AUXILIARY_POWER_UNIT_WEIGHT = 500
        self.SYSTEMS_WEIGHT = 8500
        self.FURNISHINGS_WEIGHT = 8000
        self.MWE = 115000  # Manufacturer's Weight Empty
        self.OPERATOR_ITEMS_WEIGHT = 15000
        self.OWE = 130000  # Operating Weight Empty

        # Structure Details [kg]
        self.WING_WEIGHT = 32000
        self.FUSELAGE_WEIGHT = 26000
        self.HORIZONTAL_TAIL_WEIGHT = 2200
        self.VERTICAL_TAIL_WEIGHT = 1300
        self.LANDING_GEAR_WEIGHT = 12000
        self.NOSE_GEAR_WEIGHT = int
        self.MAIN_GEAR_WEIGHT = int
        self.PYLONS_WEIGHT = 4500

        # System Details [kg]
        self.BLEED_AIR_SYSTEM_WEIGHT = 750
        self.FUEL_SYSTEM_WEIGHT = 700
        self.HYDRAULIC_SYSTEM_WEIGHT = 1600
        self.FIRE_PROTECTION_SYSTEM_WEIGHT = 250
        self.ELECTRIC_SYSTEM_WEIGHT = 4000
        self.AIR_CONDITIONING_SYSTEM_WEIGHT = 1200

        # Reference Aircraft Performance Data
        self.CLMAX_CLEAN = 1.5 # guessed value
        self.CLMAX_TO = 1.92 # guessed value
        self.CLMAX_FULL_FLAPS_SLATS = 2.15  # Clmax with full flaps & slats
        self.REFERENCE_LANDING_SPEED_KTS = 130  # Reference landing speed (Vref)
        self.REFERENCE_TAKEOFF_THRUST_PER_ENGINE_KLBF = 70.0
        self.TAKEOFF_FIELD_LENGTH_M = 3200  # Take-off field length (ISA +15°C, MTOW)

        # Reference Aircraft - 10500 nm mission
        self.PAYLOAD = 24500  # kg
        # TAKE_OFF_WEIGHT_KG_FOR_10500_NM_MISSION = 279000 same as MTOW
        self.CRUISE_MACH = 0.82
        self.LD_OPTIMUM = 24.0  # L/D optimum (M0.82 / 35000 ft)
        self.LD_cruise: float # You reach maximum range, when you fly faster than optimum lift over drag.
        self.SFC = 0.55  # lb/(h*lbf) - SFC (M0.82 / 35000 ft)
        self.INITIAL_CRUISE_ALTITUDE = 31000  # in ft
        self.CRUISE_ALTITUDE = 35000 # in ft from polar
        # Fuel masses
        self.CLIMB_FUEL = 3800  # kg
        self.CRUISE_FUEL = 111100  # kg
        self.TAXI_TAKEOFF_DESCENT_FUEL = 1500  # kg
        self.BLOCK_FUEL: float #= 116400  # kg. Sums do not need to be initialised. They can be calculated later.
        self.RESERVES = 8800  # kg
        self.TOTAL_FUEL_TO_BOARD: float #= 125100  # kg. Sums do not need to be initialised. They can be calculated later.
        self.m_0: float # kg
        #self.m_1: float # kg
        self.m_2: float # kg
        self.m_3: float # kg
        self.m_4: float # kg
        self.m_5: float # kg
        self.m_6: float # kg
        #self.m_7: float # kg
        #self.m_8: float # kg
        self.m_9: float # kg

        # Aerodynamic Polar for Mach 0.82, altitude 35000ft (FL350)
        #       C_L, C_D, L/D
        """
        self.POLAR_82_350 = np.array([[0, 0.0108, 0.0], 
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
        """

        # Aircraft Geometry
        # Main wing
        self.WING_SPAN = 70 # m
        self.WING_AREA = 490.6 # m^2
        self.WING_ASPECT_RATIO = 9.988 # -
        self.WING_TAPER_RATIO = 0.2893 # -
        self.WING_SWEEP_0 = 31.8555031613278 # deg
        self.WING_SWEEP_25 = 29.7 # deg
        self.WING_SWEEP_50: float # deg
        self.WING_THICK_1 = 0.1525 # -
        self.WING_THICK_2 = 0.1127 # -
        self.WING_THICK_3 = 0.099 # -
        self.WING_THICK_4 = 0.104 # -
        self.WING_POS_THICK = 0.5 # -, relative position of thickness , from Raymer p. 283
        self.WING_MAC = 8.439 # m
        self.WING_CHORD_ROOT = 13.245 # m
        self.WING_CHORD_KINK = 7.1 # m
        self.WING_CHORD_TIP = 2.7 # m
        self.WING_y_KINK = 12.32 # m
        self.WING_AREA_EXP: float # = WING_AREA - 5.72*12.5 # m^2, measured from 3-view-drawing
        self.WING_AREA_WET: float # = WING_AREA_EXP *(1.977+0.52*WING_THICK_2) # m^2, from Raymer p. 150
        #self.WING_FORM_FACTOR = 1.1 # -, from Raymer p. 285
        self.WING_INTERFER= 1.0 # -, Interference factor from Raymer p. 285, =1.0 For a high-wing, a mid-wing, or a well-filletted low wing, =1.1 - 1.4 for an unfilletted low wing, =1.1 for strut
        self.WING_MASS_FACTOR = (2 - 5)/100 + 1 # High Lift and ailerons inclusive, +2% for spoilers, -5% for 2 wing mounted engines, -10% for 4 wing mounted engines, -5% for gear not attached on wing, -15% for strut braced wing
        # Horizontal stabilizer
        self.HST_AREA = 71.4 # m^2
        self.HST_ASPECT_RATIO = 5.27 # -
        self.HST_TAPER_RATIO = 0.378 # -
        self.HST_SWEEP_25 = 30.0 # deg
        self.HST_THICK = 0.088 # -
        self.HST_VOL_COF = 0.483 # -
        self.HST_MAC = 3.932 # m
        self.HST_LEVER = 28.025 # m
        self.HST_POS_THICK = 0.5 # -, relative position of thickness, from Raymer p. 283
        self.HST_SPAN: float # m
        self.HST_CHORD_INNER: float # m
        self.HST_CHORD_OUTER: float # m
        self.HST_AREA_EXP = 61.8 # m^2, measured from 3-view-drawing
        self.HST_AREA_WET: float # = HST_AREA_EXP *(1.977+0.52*HST_THICK) # m^2, from Raymer p. 150
        self.HST_INTERFER = 1.04 # -, Interference factor from Raymer p. 285: =1.03 for V-Tail, = 1.04 to 1.05 for conventional tail, =1.08 for H-tail
        self.HST_MASS_FACTOR = 1.1 # k_H = 1.1 for variable-incidence tails (Flossentrimmung), k_H = 1.0 for fixed stabilizer
        # Vertical stabilizer
        self.VST_AREA = 45.2 # m^2, from 3 view drawing of Reference Aircraft
        self.VST_ASPECT_RATIO = 1.524 # -, from 3 view drawing of Reference Aircraft
        self.VST_TAPER_RATIO = 0.397 # -, from 3 view drawing of Reference Aircraft
        self.VST_SWEEP_25 = 40.0 # deg, from 3 view drawing of Reference Aircraft
        self.VST_THICK = 0.11 # -, from 3 view drawing of Reference Aircraft
        self.VST_VOL_COF = 0.035 # -, from 3 view drawing of Reference Aircraft
        self.VST_LEVER = 26.423 # m, from 3 view drawing of Reference Aircraft
        self.VST_MAC = 5.788 # m, from 3 view drawing of Reference Aircraft
        self.VST_POS_THICK = 0.5 # -, !!!guessed value!!! relative position of thickness, from Raymer p. 283
        self.VST_SPAN: float # m
        self.VST_CHORD_INNER: float # m
        self.VST_CHORD_OUTER: float # m
        self.VST_AREA_EXP: float # m^2, = self.VST_AREA
        self.VST_AREA_WET: float # = VST_AREA_EXP *(1.977+0.52*VST_THICK) # m^2, from Raymer p. 150
        self.VST_INTERFER = 1.04 # -, Interference factor from Raymer p. 285: =1.03 for V-Tail, = 1.04 to 1.05 for conventional tail, =1.08 for H-tail 
        self.VST_HST_POSTION = 0 # -, hst_height/vst_span : T-Tail = 1, conventional = 0
        self.VST_MASS_FACTOR: float # k_V = 1 for for fuselage mounted horizontal tailplane, k_V = 1 + 0.15 *(hst_area*hst_height/(vst_area*vst_span))
        # Fuselage
        self.FUS_DIAM: float
        self.FUS_HEIGHT = 5.64 # m, from "A330 AIRCRAFT CHARACTERISTICS - AIRPORT AND MAINTENANCE PLANNING" chapter 2-5-0 p.2
        self.FUS_WIDTH = 5.64 # m, from "A330 AIRCRAFT CHARACTERISTICS - AIRPORT AND MAINTENANCE PLANNING" chapter 2-5-0 p.2
        self.FUS_LEN = 62.839 # m, from 3 view drawing of Reference Aircraft
        self.FUS_AREA_TOP: float # m^2,
        self.FUS_AREA_SIDE: float # m^2, 
        self.FUS_AREA_WET: float # m^2, from Raymer p. 151
        self.FUS_AFT_SWEEP = 6 # deg, Upsweep of centerline of aft fuselage, measured from 3 view drawing of Reference Aircraft
        self.FUS_INTERFER = 1 # -, Interference factor from Raymer p. 285, =1 for fuselages
        self.FUS_MASS_FACTOR = (8-4)/100 + 1 # +8% for pressured cabin, +4% for aft-fuselage mounted engines, +7% for gear attached on fuselage, +10% for freighter, -4% for landing gear and landing gear bays completely on wing
        # Engine nacelles
        self.NAC_DIAM= 1.837*2 #m, from Type Certificate Data Sheet Trent 7000
        self.NAC_LEN = 4.775 # m, from Type Certificate Data Sheet Trent 7000
        #self.NAC_AREA_TOP_SIDE: float # m^2
        self.NAC_AREA_WET: float # from Raymer p. 151
        self.NAC_INTERFER = 1.5 # -, Interference factor from Raymer p. 285: =1.5 if nacelle is mounted directly on fuselage/wing, =1.3 if nacelle is mounted less than one diameter away from fuselage/wing, =1.0 if nacelle is mounted much beyond one diameter away from fuselage/wing
        # Gear
        self.GEAR_MASS_FACTOR = 1 # gear_mass_factor = 1 for low wing, gear_mass_factor = 1.08 for high wing
        # End reference aircraft

    # Recalculation of geometry and aerodynamics (polar)
    def recalculate(self):
        # Geometry
        # Fuselage
        self.FUS_DIAM = math.sqrt((4/math.pi)*math.pi*(self.FUS_HEIGHT/2)*(self.FUS_WIDTH/2)) # m, from Raymer p. 283
        self.FUS_AREA_TOP = self.FUS_WIDTH*self.FUS_LEN-(1.7*self.FUS_DIAM)*self.FUS_WIDTH*0.4-(3.5*self.FUS_DIAM)*self.FUS_WIDTH*0.5 #Rectangle with reduced area for nose and aft
        self.FUS_AREA_SIDE = self.FUS_HEIGHT*self.FUS_LEN-(1.7*self.FUS_DIAM)*self.FUS_HEIGHT*0.4-(3.5*self.FUS_DIAM)*self.FUS_HEIGHT*0.5 #Rectangle with reduced area for nose and aft
        self.FUS_AREA_WET = math.pi * (self.FUS_AREA_TOP + self.FUS_AREA_SIDE)/2 # m^2, from Raymer p. 150, 152
        # Engine Nacelles
        #self.NAC_DIAM = 1.837* 2 * math.sqrt(self.REFERENCE_TAKEOFF_THRUST_PER_ENGINE_KLBF/70)
        #self.NAC_AREA_TOP_SIDE = 2* self.NAC_DIAM*self.NAC_LEN
        self.NAC_AREA_WET = (self.NAC_DIAM/2)**2 * math.pi * self.NAC_LEN * 2#self.NAC_AREA_TOP_SIDE # m^2, from Raymer p. 151
        # Wing
        self.WING_ASPECT_RATIO = self.WING_SPAN**2 / self.WING_AREA # -
        half_span = self.WING_SPAN/2
        fus_radius = self.FUS_WIDTH/2
        half_area = self.WING_AREA/2
        self.WING_y_KINK = 11.8650984582827 * self.WING_AREA / 490.6 #0.32785481142857 * half_span
        x_tip = math.tan(self.WING_SWEEP_0/180*math.pi)*(half_span-fus_radius) # leading edge tip: distance in x-direction from wing root tip leading edge
        #root_chord_single_trapezoid = (fus_radius**2 * x_tip - 2 * fus_radius * half_area + 2 * (half_span * half_area - 0.5 * self.WING_y_KINK**2 * x_tip)) / (fus_radius**2 - 2 * (half_span * self.WING_TAPER_RATIO + self.WING_y_KINK) * fus_radius + half_span**2 * (self.WING_TAPER_RATIO + 1) + self.WING_y_KINK**2 * self.WING_TAPER_RATIO)
        root_chord_single_trapezoid = -0.5*(fus_radius**2 * x_tip - 2*fus_radius * half_area + 2*(half_span * half_area - 0.5 * self.WING_y_KINK**2 * x_tip)) / (half_span * self.WING_TAPER_RATIO * fus_radius - 0.5 * (half_span**2 * (self.WING_TAPER_RATIO + 1) + self.WING_y_KINK**2 * (self.WING_TAPER_RATIO - 1)))
        self.WING_CHORD_TIP = root_chord_single_trapezoid * self.WING_TAPER_RATIO
        self.WING_CHORD_KINK = self.WING_CHORD_TIP + (root_chord_single_trapezoid-self.WING_CHORD_TIP)/(fus_radius-half_span)*(self.WING_y_KINK-half_span)
        self.WING_CHORD_ROOT = self.WING_CHORD_KINK + (self.WING_y_KINK-fus_radius)*math.tan(self.WING_SWEEP_0/180*math.pi)
        # Wing rectangle lying inside fueslage (only for on wing calculated)
        area_rectangle = fus_radius*self.WING_CHORD_ROOT
        mac_rectangle = self.WING_CHORD_ROOT
        # Inner trapezoid of wing (ca. until engines) (only for on wing calculated)
        area_inner_trapezoid = (self.WING_CHORD_KINK+self.WING_CHORD_ROOT)/2*(self.WING_y_KINK-fus_radius)
        taper_ratio_inner_trapezoid = self.WING_CHORD_KINK / self.WING_CHORD_ROOT
        mac_inner_trapezoid = 2/3 * self.WING_CHORD_ROOT * (1 + taper_ratio_inner_trapezoid + taper_ratio_inner_trapezoid**2) / (1 + taper_ratio_inner_trapezoid)
        # Outer trapezoid of wing (ca. from engines til tip) (only for on wing calculated)
        area_outer_trapezoid = (self.WING_CHORD_KINK+self.WING_CHORD_TIP)/2*(half_span-self.WING_y_KINK)
        taper_ratio_outer_trapezoid = self.WING_CHORD_TIP / self.WING_CHORD_KINK
        mac_outer_trapezoid = 2/3 * self.WING_CHORD_KINK * (1 + taper_ratio_outer_trapezoid + taper_ratio_outer_trapezoid**2) / (1 + taper_ratio_outer_trapezoid)
        self.WING_MAC = (mac_rectangle*area_rectangle + mac_inner_trapezoid*area_inner_trapezoid + mac_outer_trapezoid*area_outer_trapezoid) / half_area
        # Sweep
        self.WING_SWEEP_25 = 180/math.pi*math.atan2(math.tan(self.WING_SWEEP_0/180*math.pi)*(half_span-self.WING_y_KINK)-0.25*self.WING_CHORD_KINK+0.25*self.WING_CHORD_TIP, half_span-self.WING_y_KINK)
        self.WING_SWEEP_50 = 180/math.pi*math.atan2(math.tan(self.WING_SWEEP_0/180*math.pi)*(half_span-self.WING_y_KINK)-0.5*self.WING_CHORD_KINK+0.5*self.WING_CHORD_TIP, half_span-self.WING_y_KINK)
        self.WING_AREA_EXP = self.WING_AREA - self.FUS_WIDTH*self.WING_CHORD_ROOT # m^2
        self.WING_AREA_WET = self.WING_AREA_EXP *(1.977+0.52*self.WING_THICK_2) # m^2, from Raymer p. 150
        # Horizontal Stabilizer
        self.HST_LEVER = 28.025/62.839 * self.FUS_LEN # m
        self.HST_AREA = 0.48330946718319 * self.WING_MAC * self.WING_AREA / self.HST_LEVER # m^2, Area becomes bigger, if fuselage gets shorter, in order to keep volume coefficient of reference aircraft
        self.HST_SPAN = math.sqrt(self.HST_AREA * self.HST_ASPECT_RATIO) # m
        self.HST_CHORD_INNER = 2*self.HST_AREA/(self.HST_SPAN*(self.HST_TAPER_RATIO+1)) # m
        self.HST_CHORD_OUTER = self.HST_TAPER_RATIO * self.HST_CHORD_INNER # m
        self.HST_MAC = 2/3*self.HST_CHORD_INNER*(1+self.HST_TAPER_RATIO+self.HST_TAPER_RATIO**2)/(1+self.HST_TAPER_RATIO) # m
        self.HST_AREA_EXP = self.HST_AREA - self.HST_CHORD_INNER * (self.FUS_WIDTH*0.5+self.FUS_WIDTH*0.25)/2 # m^2, measured from 3 view drawing of Reference Aircraft
        self.HST_AREA_WET = self.HST_AREA_EXP *(1.977+0.52*self.HST_THICK) # m^2, from Raymer p. 150
        # Vertical Stabilizer
        self.VST_LEVER = 26.423/62.839 * self.FUS_LEN # m
        if self.VST_HST_POSTION == 1: # due to the end-plate effect, the vertical tail becomes more effective in T-tail configuration -> Area reduces by 10%
            self.VST_AREA = 0.9 * 0.034777229048978 * self.WING_SPAN * self.WING_AREA / self.VST_LEVER # m^2, Area becomes bigger, if fuselage gets shorter, in order to keep volume coefficient of reference aircraft
        else:
            self.VST_AREA = 0.034777229048978 * self.WING_SPAN * self.WING_AREA / self.VST_LEVER # m^2, Area becomes bigger, if fuselage gets shorter, in order to keep volume coefficient of reference aircraft
        self.VST_SPAN = math.sqrt(self.VST_AREA * self.VST_ASPECT_RATIO) # m
        self.VST_CHORD_INNER = 2*self.VST_AREA/(self.VST_SPAN*(self.VST_TAPER_RATIO+1)) # m
        self.VST_CHORD_OUTER = self.VST_TAPER_RATIO * self.VST_CHORD_INNER # m
        self.VST_MAC = 2/3*self.VST_CHORD_INNER*(1+self.VST_TAPER_RATIO+self.VST_TAPER_RATIO**2)/(1+self.VST_TAPER_RATIO) # m
        self.VST_AREA_EXP = self.VST_AREA # m^2
        self.VST_AREA_WET = self.VST_AREA_EXP *(1.977+0.52*self.VST_THICK) # m^2, from Raymer p. 150
        self.VST_MASS_FACTOR = 1 + 0.15 *(self.HST_AREA/self.VST_AREA)*self.VST_HST_POSTION # k_V = 1 for for fuselage mounted horizontal tailplane, k_V = 1 + 0.15 *(hst_area*hst_height/(vst_area*vst_span)), from Torenbeek
        
        
        
        


        # Aerodynamics
        self.LD_OPTIMUM = self.calc_E_opt_endurance(self.CRUISE_ALTITUDE, self.CRUISE_MACH)
        self.LD_cruise = self.calc_E_opt_range(self.CRUISE_ALTITUDE, self.CRUISE_MACH)

        # masses
        self.BLOCK_FUEL = self.TAXI_TAKEOFF_DESCENT_FUEL + self.CLIMB_FUEL + self.CRUISE_FUEL
        self.TOTAL_FUEL_TO_BOARD = self.BLOCK_FUEL + self.RESERVES



    # Calculate c_D_0: Inputs: number of aircraft, altitude in feet, Mach or speed
    def calc_c_D0(self, altitude, Mach = None, speed = None):
    
        if altitude == None:
            raise ValueError("Missing input parameter altitude!")
        elif Mach == None and speed == None:
            raise ValueError("Missing input parameters Mach or speed")
        elif Mach != None and speed != None:
            raise ValueError("To many input parameters: Only Mach or speed is needed.")
        elif speed == None:
            speed = Mach * isa.v_sound_ft(altitude)
        else: #Mach == None
            Mach = speed / isa.v_sound_ft(altitude)
        

        # Detailed calculation, from Raymer p. 281ff.
        k_skin = 2.08*10**-5*0.3048 # meters, Skin roughness value from Raymer p. 283 Table 12.4

        # Main wing
        Re =  self.WING_MAC*speed/isa.visc_ft(altitude) # Definition of Reynoldsnumber
        Re_cutoff = 44.62*(self.WING_MAC/k_skin)**1.053*Mach**1.16 # from Raymer p. 282
        if Re < Re_cutoff:
            Cf_turb = 0.455/(math.log10(Re)**2.85*(1+0.144*Mach**2)**0.65) # from Raymer p. 282
        else:
            Cf_turb = 0.455/(math.log10(Re_cutoff)**2.85*(1+0.144*Mach**2)**0.65) # from Raymer p. 282
        Cf_lam = 1.328/math.sqrt(Re)
        Cf = 0.1*Cf_lam+0.9*Cf_turb # from Raymer p.282
        form_factor = (1+0.6/self.WING_POS_THICK*self.WING_THICK_2+100*self.WING_THICK_2**4)*(1.34*Mach**0.18*(math.cos(self.WING_SWEEP_25*math.pi/180))**0.28) # from Raymer p. 283
        c_D0_wing = Cf*form_factor*self.WING_INTERFER*self.WING_AREA_WET/self.WING_AREA
        #print("Airplane:", self.name, "Altitude:", altitude, "Wing Area:", self.WING_AREA, "Wing wetted area:", self.WING_AREA_WET, "Wing c_f:", Cf, "Wing form factor:", form_factor, self.WING_INTERFER, c_D0_wing)

        # Horizontal Stabilizer
        Re =  self.HST_MAC*speed/isa.visc_ft(altitude) # Definition of Reynoldsnumber
        Re_cutoff = 44.62*(self.HST_MAC/k_skin)**1.053*Mach**1.16 # from Raymer p. 282
        if Re < Re_cutoff:
            Cf_turb = 0.455/(math.log10(Re)**2.85*(1+0.144*Mach**2)**0.65) # from Raymer p. 282
        else:
            Cf_turb = 0.455/(math.log10(Re_cutoff)**2.85*(1+0.144*Mach**2)**0.65) # from Raymer p. 282
        Cf_lam = 1.328/math.sqrt(Re)
        Cf = 0.1*Cf_lam+0.9*Cf_turb # from Raymer p.282
        form_factor = 1.1*(1+0.6/self.HST_POS_THICK*self.HST_THICK+100*self.HST_THICK**4)*(1.34*Mach**0.18*(math.cos(self.HST_SWEEP_25*math.pi/180))**0.28) # from Raymer p. 283
        c_D0_hst = Cf*form_factor*self.HST_INTERFER*self.HST_AREA_WET/self.WING_AREA
        #print("HST wetted area:", self.HST_AREA_WET, "HST c_f:", Cf, "HST form factor:", form_factor, self.HST_INTERFER, c_D0_hst)

        # Vertical Stabilizer
        Re =  self.VST_MAC*speed/isa.visc_ft(altitude) # Definition of Reynoldsnumber
        Re_cutoff = 44.62*(self.VST_MAC/k_skin)**1.053*Mach**1.16 # from Raymer p. 282
        if Re < Re_cutoff:
            Cf_turb = 0.455/(math.log10(Re)**2.85*(1+0.144*Mach**2)**0.65) # from Raymer p. 282
        else:
            Cf_turb = 0.455/(math.log10(Re_cutoff)**2.85*(1+0.144*Mach**2)**0.65) # from Raymer p. 282
        Cf_lam = 1.328/math.sqrt(Re)
        Cf = 0.1*Cf_lam+0.9*Cf_turb # from Raymer p.282
        form_factor = 1.1*(1+0.6/self.VST_POS_THICK*self.VST_THICK+100*self.VST_THICK**4)*(1.34*Mach**0.18*(math.cos(self.VST_SWEEP_25*math.pi/180))**0.28) # from Raymer p. 283
        c_D0_vst = Cf*form_factor*self.VST_INTERFER*self.VST_AREA_WET/self.WING_AREA
        #print("VST wetted area:", self.VST_AREA_WET, "VST c_f:", Cf, "VST form factor:", form_factor, self.VST_INTERFER, c_D0_vst)

        # Fuselage
        Re =  self.FUS_LEN*speed/isa.visc_ft(altitude) # Definition of Reynoldsnumber
        Re_cutoff = 44.62*(self.FUS_LEN/k_skin)**1.053*self.CRUISE_MACH**1.16 # from Raymer p. 282
        if Re < Re_cutoff:
            Cf_turb = 0.455/(math.log10(Re)**2.85*(1+0.144*Mach**2)**0.65) # from Raymer p. 282
        else:
            Cf_turb = 0.455/(math.log10(Re_cutoff)**2.85*(1+0.144*Mach**2)**0.65) # from Raymer p. 282
        Cf_lam = 1.328/math.sqrt(Re)
        Cf = 0*Cf_lam+1*Cf_turb # from Raymer p.282
        form_factor = 1+60/(self.FUS_LEN/self.FUS_DIAM)**3+(self.FUS_LEN/self.FUS_DIAM)/400 # from Raymer p. 283
        c_D0_fus = ((Cf*form_factor*self.FUS_INTERFER*self.FUS_AREA_WET)+(3.83*(self.FUS_AFT_SWEEP*(math.pi/180))**2.5*(self.FUS_DIAM/2)**2*math.pi))/self.WING_AREA # # from Raymer p. 286
        #print("Fuselage wetted area:", self.FUS_AREA_WET, "Fuselage c_f:", Cf, "Fuselage form factor:", form_factor, self.FUS_INTERFER, c_D0_fus)

        # Engine Nacelles
        Re =  self.NAC_LEN*speed/isa.visc_ft(altitude) # Definition of Reynoldsnumber
        Re_cutoff = 44.62*(self.NAC_LEN/k_skin)**1.053*Mach**1.16 # from Raymer p. 282
        if Re < Re_cutoff:
            Cf_turb = 0.455/(math.log10(Re)**2.85*(1+0.144*Mach**2)**0.65) # from Raymer p. 282
        else:
            Cf_turb = 0.455/(math.log10(Re_cutoff)**2.85*(1+0.144*Mach**2)**0.65) # from Raymer p. 282
        Cf_lam = 1.328/math.sqrt(Re)
        Cf = 0*Cf_lam+1*Cf_turb # from Raymer p.282
        form_factor = 1+0.35/(self.NAC_LEN/self.NAC_DIAM) # from Raymer p. 283
        c_D0_nac = Cf*form_factor*self.NAC_INTERFER*self.NAC_AREA_WET/self.WING_AREA
        #print("Nacelles wetted area:", self.NAC_AREA_WET, "Nacelles c_f:", Cf, "Nacelle form factor:", form_factor, self.NAC_INTERFER, c_D0_nac)

        # Total C_D0
        c_D0 = c_D0_wing + c_D0_hst + c_D0_vst + c_D0_fus + c_D0_nac
        corr_c_D0 = 1.6067919434571 #1.532591539099 #1.0854994112593 #1.1073356183405  # Correction factor of CD_0: calculated c_D0 from reference aircraft / actual c_D0 = 0.0108
        #print("CD_O_old:", c_D0)
        c_D0 *= corr_c_D0
        #print("CD_O_new:", c_D0)
        return c_D0

    def calc_Oswald(self, altitude = None, Mach = None, speed = None):

        if Mach == None and (speed == None and altitude == None):
            raise ValueError("Missing input parameters Mach or speed and altitude!")
        elif Mach != None and speed != None:
            raise ValueError("To many input parameters: Only Mach or speed is needed.")
        elif Mach != None and speed == None:
            pass
        else: #Mach == None
            Mach = speed / isa.v_sound_ft(altitude)

        e = 1/((1+0.12*Mach**6)*(1+(0.142+(0.005*(1+1.5*(self.WING_TAPER_RATIO-0.6)**2)*self.WING_ASPECT_RATIO*(10*self.WING_THICK_2)**0.33/(math.cos(self.WING_SWEEP_25/180*math.pi))**2))+(0.1*(3*0+1)/(4+self.WING_ASPECT_RATIO)**0.8))) # from formula collection / slides Flugzeugentwurf II [Howe]
        return e

    def calc_k(self, altitude = None, Mach = None, speed = None):
        k = 1/(math.pi*self.WING_ASPECT_RATIO*self.calc_Oswald(altitude, Mach, speed))
        return k
    
    def calc_LD(self, altitude, c_L, Mach):
        c_D0 = self.calc_c_D0(altitude, Mach)
        k = self.calc_k(altitude, Mach)
        c_D = c_D0 + k * c_L**2
        LD_current = c_L / c_D
        return LD_current
    
    def calc_LD_plot(self, altitude, c_L, Mach):
        c_D0 = self.calc_c_D0(altitude = self.CRUISE_ALTITUDE, Mach = self.CRUISE_MACH)
        k = self.calc_k(altitude = self.CRUISE_ALTITUDE, Mach = self.CRUISE_MACH)
        c_D = c_D0 + k * c_L**2
        print("C_D:", c_D)
        print("C_L:", c_L)
        LD_current = c_L / c_D
        return LD_current

    # Optimum glide ratio for range
    def calc_E_opt_range(self, altitude, Mach):
        c_D0 = self.calc_c_D0(altitude, Mach)
        k = self.calc_k(altitude, Mach)
        c_L_optimum = math.sqrt(c_D0/k/3)                       #from Luftfahrttechnik slides part 6.1 page 24
        c_D_optimum = c_D0 + k * c_L_optimum**2
        LD_optimum = c_L_optimum / c_D_optimum
        return LD_optimum
    
    # Optimum glide ratio for endurance
    def calc_E_opt_endurance(self, altitude, Mach):
        c_D0 = self.calc_c_D0(altitude, Mach)
        k = self.calc_k(altitude, Mach)
        c_L_optimum = math.sqrt(c_D0/k)                        #from Luftfahrttechnik slides part 6.1 page 24
        c_D_optimum = c_D0 + k * c_L_optimum**2
        LD_optimum = c_L_optimum / c_D_optimum
        return LD_optimum

    def calc_E_take_off_gear_retracted(self):
        return 13.6
    
    def calc_E_take_off_gear_extracted(self):
        return 12.8
    
    def calc_SFC(self, altitude, Mach, climb_cruise_descent):
        """This function calculates the SFC as a funtion of the altitude [ft], the Mach number and dependent on the flight phase ("climb_cruise_descent" =4 for climb, =5 for cruise, =6 for descent)."""
        # Altitude correction
        if altitude >=36000:
            sfc = 0.54835 * (1+0.002*(altitude-36000)/1000) # from "Airbus_Design Exercise Aircraft Design Course Uni Stuttgart 2023" p.13
        else: #<36000
            sfc = 0.54835 * (1-0.003*(altitude-36000)/1000) # from "Airbus_Design Exercise Aircraft Design Course Uni Stuttgart 2023" p.13

        # Mach correction
        sfc *= (1+0.006*(Mach-0.82)/0.01)

        # Flight Phase (Thrust percentage) correction
        if climb_cruise_descent == 4:
            sfc *= 0.9 # from "Aircraft_Design_Process_2324" p.30
        elif climb_cruise_descent == 5:
            pass
        elif climb_cruise_descent == 6:
            sfc *= 4 # from "Aircraft_Design_Process_2324" p.30

        sfc *= self.SFC/0.55 # Change of SFC for Trent XWB

        return sfc
