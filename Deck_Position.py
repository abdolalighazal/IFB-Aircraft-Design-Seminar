import matplotlib.pyplot as plt
import numpy as np
import math

Deck_Length_min = 4.72 * 1000
Cargo_Length_min_values = [3.18 * 1000, (3.18 + (1 * 1.53)) , (3.18 + (2 * 1.53))]
Cargo_Length_min_edge = [770, 880]
Cargo_Height_min = 1.63 * 1000

Seat_edge_x_232 = (473.75 / 2) * 10
Seat_edge_y_232 = 42 * 2.54 * 10

Seat_edge_x_242 = (530 / 2) * 10
Seat_edge_y_242 = 42 * 2.54 * 10


def Circle(Seat_edge_x):
    Circle_Dimensions = []
    for r in np.arange(Seat_edge_x, 6000, 10):
        for Seat_edge_x in np.arange(Seat_edge_x, r):
            alpha = math.acos(Seat_edge_x / r)
            delta_y = Seat_edge_x * math.tan(alpha)
            for Cargo_Length_min in np.arange(Cargo_Length_min_values[0], Cargo_Length_min_values[2]):
                if Cargo_Length_min <= 2 * r:
                    Beta = math.acos(Cargo_Length_min / (2 * r))
                    if r * math.sin(Beta) - delta_y >= Cargo_Height_min:
                        x_limit = (Cargo_Length_min / 2) + Cargo_Length_min_edge[0]
                        y_limit = delta_y + Cargo_Length_min_edge[1]
                        if r ** 2 >= x_limit ** 2:
                            if math.sqrt((r ** 2) - (x_limit ** 2)) >= y_limit:
                                Circle_Dimensions.append([r, delta_y, Seat_edge_x])
    return Circle_Dimensions


def Ellipse(Seat_edge_x):
    delta_y_list = []
    if Seat_edge_x > Deck_Length_min / 2:
        for a in range(1000, 3000, 10):
            for b in range(1000, a, 10):
                for r_up in range(b, a, 10):
                    if Seat_edge_x <= r_up:
                        alpha = math.acos(Seat_edge_x / r_up)
                        if 0.99 <= ((a * b) / math.sqrt(
                                (b ** 2) + ((a ** 2) * (math.tan(alpha) ** 2)))) / Seat_edge_x <= 1.01:
                            delta_y = r_up * math.sin(alpha)
                            for r_down in range(b, r_up):
                                for Cargo_Length_min in Cargo_Length_min_values:
                                    if Cargo_Length_min <= (2 * r_down):
                                        beta = math.acos(Cargo_Length_min / (2 * r_down))
                                        if 0.999 <= (
                                                (a * b) / math.sqrt((b ** 2) + ((a ** 2) * (math.tan(beta) ** 2)))) / (
                                                Cargo_Length_min / 2) <= 1.001:
                                            if r_down * math.sin(beta) - delta_y > Cargo_Height_min:
                                                x_limit = (Cargo_Length_min / 2) + Cargo_Length_min_edge[0]
                                                y_limit = delta_y + Cargo_Length_min_edge[1]
                                                if math.sqrt((((a ** 2) * (b ** 2)) - ((b ** 2) * (x_limit ** 2))) / (
                                                        a ** 2)) >= y_limit:
                                                    delta_y_list.append([a, b, delta_y])
    return delta_y_list
