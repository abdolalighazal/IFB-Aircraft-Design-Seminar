import airplane_class_declaration as acd
import math
import airplane_configurations as config
import unit_conversion as unit

airplanes = config.initialise_airplanes()

#Detailed mass calculation from Torenbeek "Synthesis of Subsonic Airplane Design"
# Appendix C. Prediction of wing structural weight p.451
# C-2. Basic wing structure weight p.452f.

constant = 4.58e-3
b_ref = 1.905
b = airplanes[0].WING_SPAN
Lambda_50 = airplanes[0].WING_SWEEP_25 # actually not exactly correct
Lambda_0 = airplanes[0].WING_SWEEP_25 # actually not exactly correct
b_s = b/math.cos(Lambda_50/180*math.pi) # structural wing span
k_no = 1 + math.sqrt(b_ref/b_s) # weight penalties due to skin joints, non-tapered skin, minimum gauge, etc.
lambda_small = airplanes[0].WING_TAPER_RATIO
k_lambda = (1 + lambda_small)**0.4
k_e = 0.95 # bending moment relief factor for engines: k_e=1.0 or not wing-mounted engines, k_e=0.95 or two wing-mounted engines in front of the elastic axes, k_e=0.90 or four wing-mounted engines in front of the elastic axes
k_uc = 1 # relief factor for undercarriage: k_uc=1.0 for wing mounted-undercarriage, k_uc=0.95 undercarriage not wing mounted
w_des = airplanes[0].MZFW
v_D = unit.NM2KM(365)/3.6 # Maximum Design speed A330 365 KTS
t_c_r = airplanes[0].WING_THICK_1
k_st = 1 + 9.06e-4 * (b * math.cos(Lambda_0/180*math.pi))**3 / w_des * (v_D/100/t_c_r)**2 * math.cos(Lambda_50/180*math.pi) #extra weight required to provide stiffness against flutter
eta_s = 0.55 # distance of the strut mounting on a braced wing from the wing root
k_b = 1 - eta_s**2 # strut correction factor
n_max = 2.5 # from CS23.337
n_ult = 1.5 * n_max
w_w = airplanes[0].WING_WEIGHT

w_w_basic = constant * k_no * k_lambda * k_e * k_uc * k_st * (k_b * n_ult *(w_des - 0.8*w_w))**0.55 * b**1.675 * t_c_r**-0.45 * (math.cos(Lambda_50/180*math.pi))**-1.325
print(w_w_basic)

# C-3. HIGH-LIFT DEVICES, SPOILERS AND SPEED BRAKES
k_f1 = 1.15 # 1.0: single slotted, double slotted, fixed hinge; 1.15: double slotted, 4-bar movement1, single slotted Fowler; l.30: double slotted Fowler; 1.45: triple slotted Fowler
k_f2 = 1.0 # 1.0: slotted flaps with fixed vane; 1.25: double slotted flaps with •variable geometry", i.e. extending flaps with separately moving vanes or auxiliary flaps
k_f = k_f1 * k_f2 #represents the effect of the flap configurations
S_f = 39.4*2 # projected area of flaps (both sides), measured from 3-view drawing of reference aircraft
b_fs = 19.5*2 # structural span of flaps (both sides)
v_lf = unit.NM2KM(160)/3.6 # design speed for flaps in landing configuration (EAS)
delta_f = 40 # maximum flap deflection angle at Vlf, measured streamwise
Lambda_f = 10 # average sweep angle of flap structure (Fig. C-1)
t_c_f = 0.1 # thickness to chord ratio of flap
S_lef = 33.3 * 2 # projected area of leading edge flaps (both sides), measured from 3-view drawing of reference aircraft
S_sp = 10.76*2 # # projected area of spoilers (both sides), measured from 3-view drawing of reference aircraft

w_tef = S_f * 2.706 * k_f * (S_f*b_fs)**(3/16) * ((v_lf/100)**2 * math.sin(delta_f/180*math.pi) * math.cos(Lambda_f/180*math.pi) / t_c_f)**0.75
w_lef = 34 * S_lef # specific leading edge flap weight from Fig. C-3
w_hld = w_tef + w_lef
w_sp = 12.2 * S_sp

calib_factor = 0.80756760623797
w_w = calib_factor * (w_w_basic + 1.2 * (w_hld + w_sp))
print(w_w)


# Appendix D. The weight penalty method for fuselage structural weight prediction
