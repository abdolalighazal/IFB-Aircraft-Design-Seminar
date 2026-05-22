import csv

def create_csv_output(airplanes):
    
    variables = vars(airplanes[0])
    
    with open('Aircraft_Design_Output.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows([variables])

        for airplane in airplanes:
            values = []
            for value in variables.keys() :
                values.append(vars(airplane)[value])

            writer.writerows([values])