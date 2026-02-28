import sys
import math

if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("No coordinates provided. Usage: python3 ft_coordinate_system.py"
              " 'x,y,z' ")
    else:
        print("=== Game Coordinate System ===")
        print()
        spawn = (0, 0, 0)
        (x1, y1, z1) = spawn
        print("Position created: (10, 20, 5)")
        result = math.sqrt((10-x1)**2 + (20-y1)**2 + (5-z1)**2)
        print(f"Distance between (0, 0, 0) and (10, 20, 5): "
              f"{round(result, 2)}")
        print()
        res = []
        for x in sys.argv[1].replace(',', ' ').split():
            try:
                num = int(x)
                res.append(num)
            except ValueError as x:
                print(f"Parsing invalid coordinates: {sys.argv[1]}")
                print(f"error parsing coordinates: {x}")
                print(f"Error details - Type: {ValueError}, Args: {x}")
                quit()
        if len(res) != 3:
            print("Wrong inputs")
            quit()
        coordinates = (res[0], res[1], res[2])
        (x2, y2, z2) = coordinates
        print(f"Parsing coordinates: '{sys.argv[1]}'")
        print(f"parsed positions: ({x2}, {y2}, {z2})")
        result2 = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
        print(f"Distance between ({x1}, {y1}, {z1}) and ({x2}, {y2}, {z2}): "
              f" {round(result2, 2)}")
