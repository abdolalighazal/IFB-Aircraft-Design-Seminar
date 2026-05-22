import aircraft_constants_and_requirements as acr
import reference_aircraft_data as ref_ac
import math
import international_standard_atmosphere as isa
import matplotlib.pyplot as plt
import numpy as np
import airplane_class_declaration as acd


"""
# Recalculation of reference aircraft
# First rough estimation, from Raymer p. 280
C_fe = 0.0030 #value for Bomber and civil transport, from Raymer p.280
S_wet = ref_ac.WING_AREA_WET+ref_ac.HST_AREA_WET+ref_ac.VST_AREA_WET+ref_ac.FUS_AREA_WET+ref_ac.ENG_AREA_WET
C_D0_a = C_fe * S_wet / ref_ac.WING_AREA
C_fe_new = ref_ac.POLAR[0][1] * ref_ac.WING_AREA/S_wet
print("Version 1: C_fe value from Raymer:", C_fe)
print("Version 1: C_fe value calibrated with reference aircraft:", C_fe_new)

# Second, detailed calculation, from Raymer p. 281ff.
k_skin = 2.08*10**-5/0.3048 # m Skin roughness value from Raymer p. 283 Table 12.4

# Main wing
Re =  ref_ac.WING_MAC*isa.v_sound_ft(ref_ac.CRUISE_ALTITUDE)*ref_ac.CRUISE_MACH/isa.visc_ft(ref_ac.CRUISE_ALTITUDE) # Definition of Reynoldsnumber
Re_cutoff = 44.62*(ref_ac.WING_MAC/k_skin)**1.053*ref_ac.CRUISE_MACH**1.16 # from Raymer p. 282
if Re < Re_cutoff:
    Cf_turb = 0.455/(math.log10(Re)**2.85*(1+0.144*ref_ac.CRUISE_MACH**2)**0.65) # from Raymer p. 282
else:
    Cf_turb = 0.455/(math.log10(Re_cutoff)**2.85*(1+0.144*ref_ac.CRUISE_MACH**2)**0.65) # from Raymer p. 282
Cf_lam = 1.328/math.sqrt(Re)
Cf = 0.1*Cf_lam+0.9*Cf_turb # from Raymer p.282
form_factor = (1+0.6/ref_ac.WING_POS_THICK*ref_ac.WING_THICK_2+100*ref_ac.WING_THICK_2**4)*(1.34*ref_ac.CRUISE_MACH**0.18*(math.cos(ref_ac.WING_QUARTER_CHORD_SWEEP*math.pi/180))**0.28) # from Raymer p. 283
CD_wing = Cf*form_factor*ref_ac.WING_INTERFER*ref_ac.WING_AREA_WET/ref_ac.WING_AREA
print("Wing wetted area:", ref_ac.WING_AREA_WET, "Wing c_f:", Cf)

# Horizontal Stabilizer
Re =  ref_ac.HST_MAC*isa.v_sound_ft(ref_ac.CRUISE_ALTITUDE)*ref_ac.CRUISE_MACH/isa.visc_ft(ref_ac.CRUISE_ALTITUDE) # Definition of Reynoldsnumber
Re_cutoff = 44.62*(ref_ac.HST_MAC/k_skin)**1.053*ref_ac.CRUISE_MACH**1.16 # from Raymer p. 282
if Re < Re_cutoff:
    Cf_turb = 0.455/(math.log10(Re)**2.85*(1+0.144*ref_ac.CRUISE_MACH**2)**0.65) # from Raymer p. 282
else:
    Cf_turb = 0.455/(math.log10(Re_cutoff)**2.85*(1+0.144*ref_ac.CRUISE_MACH**2)**0.65) # from Raymer p. 282
Cf_lam = 1.328/math.sqrt(Re)
Cf = 0.1*Cf_lam+0.9*Cf_turb # from Raymer p.282
form_factor = 1.1*(1+0.6/ref_ac.HST_POS_THICK*ref_ac.HST_THICK+100*ref_ac.HST_THICK**4)*(1.34*ref_ac.CRUISE_MACH**0.18*(math.cos(ref_ac.HST_QUARTER_CHORD_SWEEP*math.pi/180))**0.28) # from Raymer p. 283
CD_hst = Cf*form_factor*ref_ac.HST_INTERFER*ref_ac.HST_AREA_WET/ref_ac.WING_AREA
print("HST wetted area:", ref_ac.HST_AREA_WET, "HST c_f:", Cf)

# Vertical Stabilizer
Re =  ref_ac.VST_MAC*isa.v_sound_ft(ref_ac.CRUISE_ALTITUDE)*ref_ac.CRUISE_MACH/isa.visc_ft(ref_ac.CRUISE_ALTITUDE) # Definition of Reynoldsnumber
Re_cutoff = 44.62*(ref_ac.VST_MAC/k_skin)**1.053*ref_ac.CRUISE_MACH**1.16 # from Raymer p. 282
if Re < Re_cutoff:
    Cf_turb = 0.455/(math.log10(Re)**2.85*(1+0.144*ref_ac.CRUISE_MACH**2)**0.65) # from Raymer p. 282
else:
    Cf_turb = 0.455/(math.log10(Re_cutoff)**2.85*(1+0.144*ref_ac.CRUISE_MACH**2)**0.65) # from Raymer p. 282
Cf_lam = 1.328/math.sqrt(Re)
Cf = 0.1*Cf_lam+0.9*Cf_turb # from Raymer p.282
form_factor = 1.1*(1+0.6/ref_ac.VST_POS_THICK*ref_ac.VST_THICK+100*ref_ac.VST_THICK**4)*(1.34*ref_ac.CRUISE_MACH**0.18*(math.cos(ref_ac.VST_QUARTER_CHORD_SWEEP*math.pi/180))**0.28) # from Raymer p. 283
CD_vst = Cf*form_factor*ref_ac.VST_INTERFER*ref_ac.VST_AREA_WET/ref_ac.WING_AREA
print("VST wetted area:", ref_ac.VST_AREA_WET, "VST c_f:", Cf)

# Fuselage
Re =  ref_ac.FUS_LEN*isa.v_sound_ft(ref_ac.CRUISE_ALTITUDE)*ref_ac.CRUISE_MACH/isa.visc_ft(ref_ac.CRUISE_ALTITUDE) # Definition of Reynoldsnumber
Re_cutoff = 44.62*(ref_ac.FUS_LEN/k_skin)**1.053*ref_ac.CRUISE_MACH**1.16 # from Raymer p. 282
if Re < Re_cutoff:
    Cf_turb = 0.455/(math.log10(Re)**2.85*(1+0.144*ref_ac.CRUISE_MACH**2)**0.65) # from Raymer p. 282
else:
    Cf_turb = 0.455/(math.log10(Re_cutoff)**2.85*(1+0.144*ref_ac.CRUISE_MACH**2)**0.65) # from Raymer p. 282
Cf_lam = 1.328/math.sqrt(Re)
Cf = 0*Cf_lam+1*Cf_turb # from Raymer p.282
form_factor = 1+60/(ref_ac.FUS_LEN/ref_ac.FUS_DIAM)**3+(ref_ac.FUS_LEN/ref_ac.FUS_DIAM)/400 # from Raymer p. 283
CD_fus = ((Cf*form_factor*ref_ac.FUS_INTERFER*ref_ac.FUS_AREA_WET)+(3.83*(ref_ac.FUS_AFT_SWEEP*(math.pi/180))**2.5*(ref_ac.FUS_DIAM/2)**2*math.pi))/ref_ac.WING_AREA # # from Raymer p. 286
print("Fuselage wetted area:", ref_ac.FUS_AREA_WET, "Fuselage c_f:", Cf)

# Engine Nacelles
Re =  ref_ac.ENG_LEN*isa.v_sound_ft(ref_ac.CRUISE_ALTITUDE)*ref_ac.CRUISE_MACH/isa.visc_ft(ref_ac.CRUISE_ALTITUDE) # Definition of Reynoldsnumber
Re_cutoff = 44.62*(ref_ac.ENG_LEN/k_skin)**1.053*ref_ac.CRUISE_MACH**1.16 # from Raymer p. 282
if Re < Re_cutoff:
    Cf_turb = 0.455/(math.log10(Re)**2.85*(1+0.144*ref_ac.CRUISE_MACH**2)**0.65) # from Raymer p. 282
else:
    Cf_turb = 0.455/(math.log10(Re_cutoff)**2.85*(1+0.144*ref_ac.CRUISE_MACH**2)**0.65) # from Raymer p. 282
Cf_lam = 1.328/math.sqrt(Re)
Cf = 0*Cf_lam+1*Cf_turb # from Raymer p.282
form_factor = 1+0.35/(ref_ac.ENG_LEN/ref_ac.ENG_DIAM) # from Raymer p. 283
CD_eng = Cf*form_factor*ref_ac.ENG_INTERFER*ref_ac.ENG_AREA_WET/ref_ac.WING_AREA
print("Nacelles wetted area:", ref_ac.ENG_AREA_WET, "Nacelles c_f:", Cf)

# Total C_D0
#CD_wing = 0.00474 #CD_min from NASA SC2-0412
CD_0_ref = CD_wing + CD_hst + CD_vst + CD_fus + CD_eng
corr_CD_0 = ref_ac.POLAR[0][1]/CD_0_ref # Correction factor of CD_0
print("Version 2: Actual C_D0 from reference aircraft:", ref_ac.POLAR[0][1])
print("Version 2: Calculated C_D0 from reference aircraft:", CD_0_ref)
print("Version 2: Correction factor of CD_0:", corr_CD_0)

# Calculation of Oswaldfactor e of reference aircraft
e_1 = 1.78*(1-0.045*ref_ac.WING_ASPECT_RATIO**0.68)-0.64 #from Raymer p.299
e_2 = 4.61*(1-0.045*ref_ac.WING_ASPECT_RATIO**0.68)*(math.cos((ref_ac.WING_QUARTER_CHORD_SWEEP)/180*math.pi))**0.15-3.1 #from Raymer p.299
e_3 = 1/((1+0.12*ref_ac.CRUISE_MACH**6)*(1+(0.142+(0.005*(1+1.5*(ref_ac.WING_TAPER_RATIO-0.6)**2)*ref_ac.WING_ASPECT_RATIO*(10*ref_ac.WING_THICK_2)**0.33/(math.cos(ref_ac.WING_QUARTER_CHORD_SWEEP/180*math.pi))**2))+(0.1*(3*0+1)/(4+ref_ac.WING_ASPECT_RATIO)**0.8))) # from formula collection / slides Flugzeugentwurf II [Howe]
k_1 = 1/(math.pi*ref_ac.WING_ASPECT_RATIO*e_1)
k_2 = 1/(math.pi*ref_ac.WING_ASPECT_RATIO*e_2)
k_3 = 1/(math.pi*ref_ac.WING_ASPECT_RATIO*e_3)
"""
def polar_plot(airplanes):

    c_L = np.linspace(0, 0.75, num=16)
    # C_L - C_D Polar 35000ft
    plt.plot(airplanes[1].calc_c_D0(altitude=35000, Mach = 0.85, speed = None)+airplanes[1].calc_k(altitude=35000, Mach = 0.85, speed = None)*c_L**2, c_L, 'b', label = "New design: FL350, Ma=0.85")
    plt.plot(airplanes[0].calc_c_D0(altitude=35000, Mach = 0.82, speed = None)+airplanes[0].calc_k(altitude=35000, Mach = 0.82, speed = None)*c_L**2, c_L,'r', label = "Reference aircraft recalculated: FL350, Ma=0.82")
    plt.plot(ref_ac.POLAR[:,1], ref_ac.POLAR[:,0],'k+', label = "Reference data from Airbus: FL350, Ma=0.82")
    #plt.plot(ref_ac.POLAR[0,1]+k_3*c_L**2, c_L, 'k', label = "Oswald Method 3")
    # 3rd Oswald method is most favourable. Correct values of polar calculation only for c_L < 0.5. 
    # During cruise of reference aircraft: 0.289 < c_L < 0.486

    plt.xlabel(r'Drag coefficent $c_{D}$ [-]')
    plt.ylabel(r'Lift coefficent $c_{L}$ [-]')
    plt.legend()
    plt.minorticks_on()
    plt.grid(visible=True, which='major', linestyle='-')
    plt.grid(visible=True, which='minor', linestyle='--')
    plt.show()

    # L/D - C_L Polar 35000ft
    plt.plot(c_L, c_L/(airplanes[1].calc_c_D0(altitude=35000, Mach = 0.85, speed = None)+airplanes[1].calc_k(altitude=35000, Mach = 0.85, speed = None)*c_L**2), 'b', label = "New design: FL350, Ma=0.85")
    plt.plot(c_L, c_L/(airplanes[0].calc_c_D0(altitude=35000, Mach = 0.82, speed = None)+airplanes[0].calc_k(altitude=35000, Mach = 0.82, speed = None)*c_L**2), 'r', label = "Reference aircraft recalculated: FL350, Ma=0.82")
    plt.plot(ref_ac.POLAR[:,0], ref_ac.POLAR[:,2],'k+', label = "Reference data from Airbus: FL350, Ma=0.82")
    #plt.plot(ref_ac.POLAR[0,1]+k_3*c_L**2, c_L, 'k', label = "Oswald Method 3")
    # 3rd Oswald method is most favourable. Correct values of polar calculation only for c_L < 0.5. 
    # During cruise of reference aircraft: 0.289 < c_L < 0.486

    plt.xlabel(r'Lift coefficent $c_{L}$ [-]')
    plt.ylabel(r'Lift over drag $L/D$ [-]')
    plt.legend()
    plt.minorticks_on()
    plt.grid(visible=True, which='major', linestyle='-')
    plt.grid(visible=True, which='minor', linestyle='--')
    plt.show()

    # L/D - C_L Polar various altitudes
    plt.plot(c_L, c_L/(airplanes[1].calc_c_D0(altitude=31000, Mach = 0.85, speed = None)+airplanes[1].calc_k(altitude=31000, Mach = 0.85, speed = None)*c_L**2), 'r', label = "FL 310, Ma=0.85")
    plt.plot(c_L, c_L/(airplanes[1].calc_c_D0(altitude=33000, Mach = 0.85, speed = None)+airplanes[1].calc_k(altitude=33000, Mach = 0.85, speed = None)*c_L**2), 'b', label = "FL 330, Ma=0.85")
    plt.plot(c_L, c_L/(airplanes[1].calc_c_D0(altitude=35000, Mach = 0.85, speed = None)+airplanes[1].calc_k(altitude=35000, Mach = 0.85, speed = None)*c_L**2), 'y', label = "FL 350, Ma=0.85")
    plt.plot(c_L, c_L/(airplanes[1].calc_c_D0(altitude=37000, Mach = 0.85, speed = None)+airplanes[1].calc_k(altitude=37000, Mach = 0.85, speed = None)*c_L**2), 'g', label = "FL 370, Ma=0.85")
    plt.plot(c_L, c_L/(airplanes[1].calc_c_D0(altitude=39000, Mach = 0.85, speed = None)+airplanes[1].calc_k(altitude=39000, Mach = 0.85, speed = None)*c_L**2), 'k', label = "FL 390, Ma=0.85")
    #plt.plot(ref_ac.POLAR[0,1]+k_3*c_L**2, c_L, 'k', label = "Oswald Method 3")
    # 3rd Oswald method is most favourable. Correct values of polar calculation only for c_L < 0.5. 
    # During cruise of reference aircraft: 0.289 < c_L < 0.486

    plt.xlabel(r'Lift coefficent $c_{L}$ [-]')
    plt.ylabel(r'Lift over drag $L/D$ [-]')
    plt.legend()
    plt.minorticks_on()
    plt.grid(visible=True, which='major', linestyle='-')
    plt.grid(visible=True, which='minor', linestyle='--')
    plt.show()

    """
    block_fuels = []
    spans = []
    n = len(airplanes)
    for airplane in airplanes:
        block_fuels.append(airplane.BLOCK_FUEL)
        spans.append(airplane.WING_SPAN)
    
    del block_fuels[11]
    del spans[11]

    plt.plot(spans[0], block_fuels[0], 'xk', label = "Reference Aircraft")
    plt.plot(spans[1:n], block_fuels[1:n], 'r', label = "New design")
    plt.xlabel(r'Span $b$ [m]')
    plt.ylabel(r'Block fuel [kg]')
    plt.legend()
    plt.minorticks_on()
    plt.grid(visible=True, which='major', linestyle='-')
    plt.grid(visible=True, which='minor', linestyle='--')
    plt.show()
    """

    block_fuels = []
    upsweep_angles = []
    n = len(airplanes)
    for airplane in airplanes:
        block_fuels.append(airplane.BLOCK_FUEL)
        upsweep_angles.append(airplane.FUS_AFT_SWEEP)
    
    plt.plot(upsweep_angles[0], block_fuels[0], 'xk', label = "Reference Aircraft")
    plt.plot(upsweep_angles[1:n], block_fuels[1:n], 'r', label = "New design")
    plt.xlabel(r'Fuselage aft upsweep angle [°]')
    plt.ylabel(r'Block fuel [kg]')
    plt.legend()
    plt.minorticks_on()
    plt.grid(visible=True, which='major', linestyle='-')
    plt.grid(visible=True, which='minor', linestyle='--')
    plt.show()
    #"""