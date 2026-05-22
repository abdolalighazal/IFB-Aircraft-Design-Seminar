import math


def DOC(BF, MTOM, R, PL, OME, F_SLS):
    # BF: Block fuel [kg]
    # MTOM: Maximum Take-off Mass [kg]
    # R: FLight Route [km]
    # PL: Payload(Nutzlastmasse) [kg]
    # OME: Operating empty mass [t]
    # F_SLS: Static thrust in H=0 [t] (Attention!: Converting Force to Weight)

    # Utilization
    Flight_Duration_avg = 21  # [h] (Estimation)
    Flight_per_Week = 2  # (Estimation)
    OT_pa = Flight_per_Week * Flight_Duration_avg * 52  # Annual operating time
    FT = Flight_Duration_avg  # Average flight time per flight
    BTS = 67/60  # [h] Block Time Supplement (Estimation)
    FC = OT_pa / (FT + BTS)
    print('FC=', FC)

    def Inflation(value):
        inflation = 3  # Annually percent
        years = 14
        for i in range(years):
            value = value*(1+(inflation/100))
        return value

    # DOC_fuel
    K_fuel = 2.68  # Fuel costs
    DOC_fuel = BF * K_fuel * FC
    print('DOC fuel = ', DOC_fuel)

    # DOC_nav (Navigation fees)
    K_nav = Inflation(0.7)  # [€/kg] Navigation rate
    DOC_nav = K_nav * R * math.sqrt(MTOM / 50) * 50
    print('DOC nav = ', DOC_nav)

    # DOC_ldg
    K_ldg = Inflation(0.01)  # [€/kg] Landing fee rate
    DOC_ldg = K_ldg * MTOM * FC
    print('DOC ldg = ', DOC_ldg)

    # DOC_grd
    K_grd = Inflation(0.1)  # [€/kg] Clearance rate
    DOC_grd = K_grd * PL * FC
    print('DOC grd = ', DOC_grd)

    # DOC_fees
    DOC_fees = DOC_nav + DOC_ldg + DOC_grd
    print('DOC fees = ', DOC_fees)

    # DOC_AF_mat (Material costs (repair & replacement))
    DOC_AF_mat = ((OME * ((0.21 * FT) + 13.7)) + 57.5) * FC
    print('DOC Af_mat = ', DOC_AF_mat)

    # DOC_AF_per (Costs for maintenance personnel)
    LR = Inflation(50)  # [€/h] Hourly salary
    B = 2  # [-] General expenses surcharge
    DOC_AF_per = LR * (1 + B) * ((0.655 + (0.01 * OME * FT)) + 0.254 + (0.01 * OME)) * FC
    print('DOC AF_per = ', DOC_AF_per)

    # DOC_eng (Costs for engine maintenance)
    N_eng = 2  # [-] Number of engines
    DOC_eng = (N_eng * (1.5 * F_SLS + (30.5 * FT) + 10.6)) * FC
    print('DOC eng = ', DOC_eng)

    # DOC_maint
    DOC_maint = DOC_AF_mat + DOC_AF_per + DOC_eng
    print('DOC maint = ', DOC_maint)

    # DOC_crew
    N_crew = 8  # Number of crews per aircraft
    K_CC = Inflation(300000)  # [€/a] Average salary of a cockpit crew
    K_FA = Inflation(60000)  # [€/a] Average salary of a flight attendant
    N_FA = 2  # 1:50 PAX - Number of flight attendants
    DOC_crew = N_crew * (K_CC + (K_FA * N_FA))
    print('DOC crew = ', DOC_crew )

    # DOC_cap (Cost of capital)
    K_OME = Inflation(1.150)  # [€/kg] Cost per kg OME
    K_eng = Inflation(2500)  # [€/kg] Price per kg engine
    M_eng = 7277  # [kg] Mass off each engine
    IR = 5/100  # [% a/c price] Interest rate
    F_RV = 10/100  # [% a/c price] Residual value factor
    DP = 14  # [a] Depreciation period
    A = IR * ((1 - F_RV * (1 / (1 + IR)) ** DP) / (1 - (1 / (1 + IR)) ** DP))  # Annual instalment
    Ins = 0.5/100  # [% a/c price] Insurance rate
    DOC_cap = (K_OME * (OME - (M_eng * N_eng)) + (K_eng * M_eng * N_eng)) * (A + Ins)
    print('DOC cap = ', DOC_cap)

    DOC_Total = DOC_fuel + DOC_fees + DOC_maint + DOC_crew + DOC_cap
    print('DOC total = ', DOC_Total)
    DOC_per_Flight = DOC_Total/52/2
    print('DOC_per_Flight = ', DOC_per_Flight)
