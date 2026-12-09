total = 0
print("Skriv inn heltall for å summere dem. Skriv 0 for å avslutte.")
x = int(input("Tall: "))
while x != 0:
    x = int(input("Tall: "))
    total = total + x
    print(f"Løpende sum: {total}")
print(f"Total sum: {total}")

