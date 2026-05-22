import matplotlib.pyplot as plt
import numpy as np
import math
import Deck_Position as DP

Seat_Condition_x_232 = DP.Seat_edge_x_232
Seat_Condition_y_232 = DP.Seat_edge_y_232

Seat_Condition_x_242 = DP.Seat_edge_x_242
Seat_Condition_y_242 = DP.Seat_edge_y_242

Headroom_x_232 = 208.75 * 10
Headroom_y_232 = 165.1 * 10

Headroom_x_242 = 236.875 * 10
Headroom_y_242 = 165.1 * 10


def Circle_perimeter(r):
    perimeter = 2 * math.pi * r
    return perimeter


def Ellipse_perimeter(a, b):
    perimeter = (a + b) * math.pi * (1 + ((3 * ((a - b) ** 2)) / (
            ((a + b) ** 2) * (10 + math.sqrt(4 + (((-3) * ((a - b) ** 2)) / ((a + b) ** 2)))))))
    return perimeter


def DBubble_perimeter(r, alpha):
    perimeter = 2 * r * math.pi + r * math.cos(alpha) * 4
    return perimeter


def P_E_Circle(x, y, label, line_style, width, color):
    perimeter_values = [14000]
    b_a_values = [1]
    for r in range(1000, 6000):
        for delta_y_list in DP.Circle(x):
            if r == delta_y_list[0]:
                delta_y = delta_y_list[1]
                r = delta_y_list[0]
                if 0.999 < ((x ** 2) / (r ** 2)) + ((y - delta_y) ** 2) / (r ** 2) < 1.001:
                    perimeter_values.append(Circle_perimeter(r))
                    b_a_values.append(r / r)
    perimeter_values.append(25000)
    b_a_values.append(1)
    plt.plot(b_a_values, perimeter_values, label=label, linestyle=line_style, linewidth=width, color=color)


def Circle_Headroom(x, y, Headroom_x, Headroom_y, label, line_style, width, color):
    perimeter_values = []
    b_a_values = []
    r_values = []
    for r in np.arange(1000, 6000):
        print(r)
        for Circle_Dimensions in DP.Circle(x):
            if r == Circle_Dimensions[0]:
                r = Circle_Dimensions[0]
                delta_y = Circle_Dimensions[1]
                x = Circle_Dimensions[2]
                if math.sqrt((r ** 2) - (x ** 2)) >= (y - delta_y):
                    if math.sqrt((r ** 2) - (Headroom_x ** 2)) >= (Headroom_y - delta_y):
                        perimeter_values.append(Circle_perimeter(r))
                        b_a_values.append(r / r)
                        r_values.append(r)
    plt.scatter(b_a_values[0], perimeter_values[0], color=color, marker='x', s=50)
    plt.text(b_a_values[0], perimeter_values[0], f'r={r_values[0] / 1000} m  ', ha='right', va='center', fontsize=7, color=color)
    plt.plot(b_a_values, perimeter_values, label=label, linestyle=line_style, linewidth=width, color=color)


def P_E_Ellipse(x, y, label, color):
    perimeter_values = []
    b_a_values = []
    List = []
    for a in range(1000, 6000):
        for b in range(1000, 6000):
            if a > b:
                if 0.999 < ((x ** 2) / (a ** 2)) + (y ** 2) / (b ** 2) < 1.001:
                    perimeter_values.append(Ellipse_perimeter(a, b))
                    b_a_values.append(b / a)
                    List.append([b, a, Ellipse_perimeter(a, b)])
    plt.plot(b_a_values, perimeter_values, label=label, color=color)


def Ellipse_Headroom(x, y, Headroom_x, Headroom_y, label, line_style, width, color, size):
    perimeter_values = []
    b_a_values = []
    for a in np.arange(1000, 3000, 25):
        for b in np.arange(a, 3000, 25):
            for delta_y_list in DP.Ellipse(x):
                if a == delta_y_list[0] and b == delta_y_list[1]:
                    delta_y = delta_y_list[2]
                    a = delta_y_list[0]
                    b = delta_y_list[1]
                    if math.sqrt((((a**2)*(b**2)) - ((x**2)*(b**2)))/(a**2)) >= (y - delta_y):
                        if math.sqrt(((a**2)*(b**2))-((Headroom_x**2)*(b**2))) >= (Headroom_y - delta_y):
                            perimeter_values.append(Ellipse_perimeter(a, b))
                            b_a_values.append(b / a)
                            print(a, b, Ellipse_perimeter(a, b), delta_y, )
    #plt.scatter(b_a_values[0], perimeter_values[0], color=color, marker='x', s=50)
    #plt.text(b_a_values[0], perimeter_values[0], f'r={r_values[0] / 1000} m  ', ha='right', va='center', fontsize=7,
    #         color=color)
    plt.scatter(b_a_values, perimeter_values, label=label, linestyle=line_style, linewidth=width, color=color, s=size)


def P_E_DBubble(x, y, line_lable, color):
    perimeter_values = []
    b_a_values = []
    for r in np.arange(1000, 6000, 0.1):
        for alpha in np.arange(0, math.pi / 2, math.pi / 1000):
            if 0.99999 < (((x - (r * math.cos(alpha))) ** 2) / (r ** 2)) + ((y ** 2) / (r ** 2)) < 1.0001:
                perimeter_values.append(DBubble_perimeter(r, alpha))
                a = r * (1 + math.cos(alpha))
                b = r
                b_a_values.append(b / a)
    plt.plot(b_a_values, perimeter_values, label=line_lable, color=color)


P_E_Circle(Seat_Condition_x_232, Seat_Condition_y_232, '2-3-2 - Circle - seat edge -> attached to the circumference', '-', 2, 'red')
Circle_Headroom(Seat_Condition_x_232, Seat_Condition_y_232, Headroom_x_232, Headroom_y_232,
                '2-3-2 - Circle (Headroom Height + Cargo Dimension pleased)', '-', 5, 'red')
P_E_Circle(Seat_Condition_x_242, Seat_Condition_y_242, '2-4-2 - Circle - seat edge -> attached to the circumference', '-', 1, 'blue')
Circle_Headroom(Seat_Condition_x_242, Seat_Condition_y_242, Headroom_x_242, Headroom_y_242,
                '2-4-2 - Circle (Headroom Height + Cargo Dimension pleased)', '-', 5, 'blue')

P_E_Ellipse(Seat_Condition_x_232, Seat_Condition_y_232, '2-3-2 - Ellipse - seat edge -> attached to the circumference', 'green')
Ellipse_Headroom(Seat_Condition_x_232, Seat_Condition_y_232, Headroom_x_232, Headroom_y_232,
                 '2-3-2 - Ellipse (Headroom Height + Cargo Dimension pleased) ', '-', 5, 'green')
P_E_Ellipse(Seat_Condition_x_242, Seat_Condition_y_242, '2-4-2 - Ellipse - seat edge -> attached to the circumference', 'orange')
Ellipse_Headroom(Seat_Condition_x_242, Seat_Condition_y_242, Headroom_x_242, Headroom_y_242,
                 '2-4-2 - Ellipse (Headroom Height + Cargo Dimension pleased)', '-', 5, 'orange', 1)

P_E_DBubble(Seat_Condition_x_232, Seat_Condition_y_232, '2-3-2 Layout - Double Bubble', 'pink')
P_E_DBubble(Seat_Condition_x_242, Seat_Condition_y_242, '2-4-2 Layout - Double Bubble', 'magenta')

# Plot Settings
plt.xlabel(r'$\frac{b}{a}$ [-]')
plt.ylabel("Perimeter [mm]")
plt.xlim((0.2, 1.1))
# plt.ylim((14000, 20000))

plt.legend(fontsize='9')
plt.grid()
plt.show()
