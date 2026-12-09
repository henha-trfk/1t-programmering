import math

a = float(input("Andregradskoeffisient: "))
b = float(input("Førstegradskoeffisient: "))
c = float(input("Konstantledd: "))

d = b**2 - 4*a*c

if d > 0:
    x_1 = (-b - math.sqrt(d)) / (2*a)
    x_2 = (-b + math.sqrt(d)) / (2*a)
    print(f"Nullpunktene til {a}x^2 + {b}x + {c} er {x_1} og {x_2}")
    
    