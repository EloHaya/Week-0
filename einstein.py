speed_of_light = 300000000

def calculate_energy(mass):
    return mass * speed_of_light**2

def main():
    mass = int(input("m:"))
    energy = calculate_energy(mass)
    print(f"E:{energy}")

main()