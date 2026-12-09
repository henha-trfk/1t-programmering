# Oppgave 1: Lær om variabler i Python
# En variabel er som en boks som lagrer en verdi

# Oppgave A: Opprett variabler
navn = "Ola"
alder = 15
høyde = 180.5
er_elev = True

# Oppgave B: Skriv ut variablene
print(f"Navn: {navn}")
print(f"Alder: {alder}")
print(f"Høyde: {høyde}")
print(f"Er student: {er_elev}")

# Oppgave C: Endre variablene
alder = 16
høyde = høyde + 0.5

print("\n--- Oppdatert informasjon ---")
print(f"Navn: {navn}")
print(f"Alder: {alder}")
print(f"Høyde: {høyde}")

# Oppgave D: Opprett dine egne variabler
# Skriv din egen navn, alder og favorittfag her
# Eksempel: mitt_navn = "..."

mitt_navn = input("Hva heter du? ")
min_alder = int(input("Hvor gammel er du? "))
favoritt_fag = input("Hva er ditt favorittfag? ")

print(f"\nHei, {mitt_navn}! Du er {min_alder} år og liker {favoritt_fag}")