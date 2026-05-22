import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

def calculate_weights_and_balance(airplane):
    # Group Weight Breakdown
    
    # Group 1 [Structure]: Wing, Fuselage, Empennage, Landing Gear, Pylons
    # According to Air Ops (Regulation (EU) 965/2012 on air operations) Annex IV CAT.POLMAB (Section 3, Chapter I)
    # weight_groups = {'structure': 
    #                     {'wing': {'weight': airplane.WING_WEIGHT, 'lever_arm_x' : 120, 'lever_arm_y': 0, 'lever_arm_z': 0},
    #                      'fuselage': {'weight': airplane.FUSELAGE_WEIGHT, 'lever_arm_x' : 120, 'lever_arm_y': 0, 'lever_arm_z': 0},
    #                      'horizontal_tail': {'weight': airplane.HORIZONTAL_TAIL_WEIGHT, 'lever_arm_x' : 120, 'lever_arm_y': 0, 'lever_arm_z': 0},
    #                      'vertical_tail': {'weight': airplane.VERTICAL_TAIL_WEIGHT, 'lever_arm_x' : 120, 'lever_arm_y': 0, 'lever_arm_z': 0},
    #                      'pylon': {'weight': airplane.PYLON_WEIGHT, 'lever_arm_x' : 120, 'lever_arm_y': 0, 'lever_arm_z': 0},
    #                      'landing_gear': {'weight': airplane.LANDING_GEAR_WEIGHT, 'lever_arm_x' : 120, 'lever_arm_y': 0, 'lever_arm_z': 0}
    #                      },
    #                 'systems':
    #                     {'bleed_air_system': {'weight': airplane.BLEED_AIR_SYSTEM_WEIGHT, 'lever_arm_x' : 120, 'lever_arm_y': 0, 'lever_arm_z': 0},
    #                      'fuel_system': {'weight': airplane.FUEL_SYSTEM_WEIGHT, 'lever_arm_x' : 120, 'lever_arm_y': 0, 'lever_arm_z': 0},
    #                      'hydraulics_system': {'weight': airplane.HYDRAULIC_SYSTEM_WEIGHT, 'lever_arm_x' : 120, 'lever_arm_y': 0, 'lever_arm_z': 0},
    #                      'fire_protection_system': {'weight': airplane.FIRE_PROTECTION_SYSTEM_WEIGHT, 'lever_arm_x' : 120, 'lever_arm_y': 0, 'lever_arm_z': 0},
    #                      'electrical_system': {'weight': airplane.ELECTRIC_SYSTEM_WEIGHT, 'lever_arm_x' : 120, 'lever_arm_y': 0, 'lever_arm_z': 0},
    #                      'air_conditioning_system': {'weight': airplane.AIR_CONDITIONING_SYSTEM_WEIGHT, 'lever_arm_x' : 120, 'lever_arm_y': 0, 'lever_arm_z': 0},
    #                      'auxillary_power_unit': {'weight': airplane.AUXILIARY_POWER_UNIT_WEIGHT, 'lever_arm_x' : 120, 'lever_arm_y': 0, 'lever_arm_z': 0},
    #                      },
    #                 'powerplant': 
    #                     {'engine_nacelle': {'weight': airplane.EQUIPPED_ENGINES_WEIGHT, 'lever_arm_x' : 120, 'lever_arm_y': 0, 'lever_arm_z': 0},
    #                     # {'engine_nacelle': {'weight': airplane.EQUIPPED_ENGINES_WEIGHT, 'lever_arm_x' : 120, 'lever_arm_y': 0, 'lever_arm_z': 0},
    #                     #  'fuel': {'weight': airplane.FUEL_WEIGHT, 'lever_arm_x' : 120, 'lever_arm_y': 0, 'lever_arm_z': 0}
    #                      },
    #                 'furnishings': 
    #                     {'furnishings': {'weight': airplane.FURNISHINGS_WEIGHT, 'lever_arm_x' : 120, 'lever_arm_y': 0, 'lever_arm_z': 0}
    #                      },
    #                 'operator_items': 
    #                     {'operator_items': {'weight': airplane.OPERATOR_ITEMS_WEIGHT, 'lever_arm_x' : 120, 'lever_arm_y': 0, 'lever_arm_z': 0}
    #                      }
    #                 } 
                        
    # landing_gear_nose = airplane.LANDING_GEAR_WEIGHT * 0.15
    # landing_gear_main = airplane.LANDING_GEAR_WEIGHT * 0.85

    # groups to calculate
# Define components separately from groups for flexibility
    components = {
        'fuselage': {'weight': airplane.FUSELAGE_WEIGHT, 'lever_arm_x': airplane.FUS_LEN * 0.435},
        'horizontal_tail': {'weight': airplane.HORIZONTAL_TAIL_WEIGHT, 'lever_arm_x': 56.84},
        'vertical_tail': {'weight': airplane.VERTICAL_TAIL_WEIGHT, 'lever_arm_x': 54.5},
        'landing_gear_nose': {'weight': airplane.NOSE_GEAR_WEIGHT, 'lever_arm_x': 4.605},
        'auxillary_power_unit': {'weight': airplane.AUXILIARY_POWER_UNIT_WEIGHT, 'lever_arm_x': airplane.FUS_LEN * 0.95},
        'bleed_air_system': {'weight': airplane.BLEED_AIR_SYSTEM_WEIGHT, 'lever_arm_x': airplane.FUS_LEN * 0.5},
        'hydraulics_system': {'weight': airplane.HYDRAULIC_SYSTEM_WEIGHT, 'lever_arm_x': airplane.FUS_LEN * 0.5},
        'fire_protection_system': {'weight': airplane.FIRE_PROTECTION_SYSTEM_WEIGHT, 'lever_arm_x': airplane.FUS_LEN * 0.5},
        'electrical_system': {'weight': airplane.ELECTRIC_SYSTEM_WEIGHT, 'lever_arm_x': airplane.FUS_LEN * 0.5},
        'air_conditioning_system': {'weight': airplane.AIR_CONDITIONING_SYSTEM_WEIGHT, 'lever_arm_x': airplane.FUS_LEN * 0.5},
        'furnishings': {'weight': airplane.FURNISHINGS_WEIGHT, 'lever_arm_x': airplane.FUS_LEN * 0.5},
        'operator_items': {'weight': airplane.OPERATOR_ITEMS_WEIGHT, 'lever_arm_x': airplane.FUS_LEN * 0.5},
        'wing': {'weight': airplane.WING_WEIGHT, 'lever_arm_x': 30.18},
        'landing_gear_main': {'weight': airplane.MAIN_GEAR_WEIGHT, 'lever_arm_x': 29.75},
        'fuel_system': {'weight': airplane.FUEL_SYSTEM_WEIGHT, 'lever_arm_x': airplane.FUS_LEN * 0.5},
        'engine_nacelle': {'weight': airplane.EQUIPPED_ENGINES_WEIGHT, 'lever_arm_x': 24.3},
        'pylon': {'weight': airplane.PYLONS_WEIGHT, 'lever_arm_x': 24.3},
        'payload': {'weight': airplane.PAYLOAD, 'lever_arm_x': 18.218},
        'fuel_center': {'weight': airplane.TOTAL_FUEL_TO_BOARD*0.77, 'lever_arm_x': 24.02},
        'fuel_wings': {'weight': airplane.TOTAL_FUEL_TO_BOARD*0.23, 'lever_arm_x': 30.18}
    }

    # Define groups by referencing the components
    # cog_groups = {
    #     'fuselage_group': ['fuselage', 'horizontal_tail', 'vertical_tail', 'landing_gear_nose', 
    #                     'auxillary_power_unit', 'bleed_air_system', 'hydraulics_system', 
    #                     'fire_protection_system', 'electrical_system', 'air_conditioning_system', 
    #                     'furnishings', 'operator_items'],
    #     'wing_group': ['wing', 'landing_gear_main', 'fuel_system', 'engine_nacelle', 'pylon'],
    #     'variable_payload_group': ['payload'],
    #     'variable_fuel_group': ['fuel_center', 'fuel_wings']
    # }
    cog_groups = {
        'mass_structure': [
            'wing', 'horizontal_tail', 'vertical_tail', 'fuselage', 'pylon', 
            'landing_gear_main', 'landing_gear_nose'
        ],

        'equipped_engines': ['engine_nacelle'],
        'APU' : ['auxillary_power_unit'],

        'mass_SYSTEMS': [
            'bleed_air_system', 'hydraulics_system', 'fire_protection_system', 
            'electrical_system', 'air_conditioning_system', 'fuel_system'
        ],

        'furnishings' : ['furnishings'],     
        
           
        'operator_items': [ 'operator_items'],

        'payload_group' : ['payload'],
        'fuel_group': ['fuel_center', 'fuel_wings']
    }

    # Function to calculate COG and print details, adjusted to use the new structure
    def calculate_cog_and_print_details(components, cog_groups):
        total_weight = 0
        total_moment_x = 0

        total_weight_all_groups = 0

        for group_name, component_names in cog_groups.items():
            group_weight = sum(components[name]['weight'] for name in component_names)
            total_weight_all_groups += group_weight
            print(f"\n{group_name} - Total Weight: {group_weight} kg")
            
            for name in component_names:
                component = components[name]
                print(f"\t{name} - Weight: {component['weight']} kg, Lever Arm X: {component['lever_arm_x']} m")
                total_weight += component['weight']
                total_moment_x += component['weight'] * component['lever_arm_x']

        if total_weight == 0:
            return 0  # To avoid division by zero

        cog_x = total_moment_x / total_weight
        print('total weight: ', total_weight)
        return cog_x

    initial_cog_x = calculate_cog_and_print_details(components, cog_groups)
    print(f"\nInitial Center of Gravity (X): {initial_cog_x:.2f} m")

# Nose to Wing l.e. root is 19.34m
# MAC 0% is 25,352m MAC 100% is 33,991m
# COG MWE is 28.14 m so 32.27% of MAC
# COG OWE is 28.48 m so 36.21% of MAC
# COG OWE+Payload is 26.80 m so 16.76% of MAC
# COG MZFM is 26.80 m so 16.76% of MAC
# COG MZFM+ Total fuel to board is 26.23 m so  10.16% of MAC

def plot_loading_digram(airplane):
    # Hypothetical crossing points
    new_points = np.array([
        (32.27, airplane.MWE),
        (36.21, airplane.OWE),
        (16.76, airplane.OWE + airplane.PAYLOAD),
        # (10.16, airplane.MZFW),
        # (10.16, airplane.MZFW + airplane.TOTAL_FUEL_TO_BOARD),
        # (15.16, airplane.MZFW + airplane.TOTAL_FUEL_TO_BOARD+ 30000)
        # ... (add all your crossing points here)
    ])


    # Extract the x and y coordinates
    x_data_new, y_data_new = new_points[:, 0], new_points[:, 1]

    # Fit a polynomial to the data points
    # Degree of the polynomial is one less than the number of points for an exact fit
    degree = len(new_points) - 1

    # Fit a polynomial with y as the independent variable and x as the output
    coefficients_y_to_x = np.polyfit(y_data_new, x_data_new, degree)

    # Create a polynomial function from the coefficients for the inverse fit
    p_y_to_x = np.poly1d(coefficients_y_to_x)

    # Generate y values for the fitted curve (now used as the independent variable)
    y_fit_new_inverse = np.linspace(min(y_data_new), max(y_data_new), 1000)
    # Generate x values for the fitted curve
    x_fit_new_inverse = p_y_to_x(y_fit_new_inverse)

    # Plot the original data points and the fitted curve along the y-axis
    plt.figure(figsize=(10, 6))
    plt.scatter(x_data_new, y_data_new, color='red', label='Data Points')
    plt.plot(x_fit_new_inverse, y_fit_new_inverse, label='Fitted Curve', color='blue')
    plt.title('Curve Fit to Given Points (Along Y-Axis)')
    plt.xlabel('Y')
    plt.ylabel('X')
    plt.legend()
    plt.show()