total = 0
print("Skriv inn heltall for å summere dem. Skriv 0 for å avslutte.")
while True:
    try:
        x = int(input("Tall: "))
    except ValueError:
        print("Ugyldig tall — prøv igjen.")
        continue
    if x == 0:
        break
    total += x
    print(f"Løpende sum: {total}")
print(f"Total sum: {total}")


