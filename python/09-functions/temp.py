def temperature(f,k):
    C = int(input("Temperature_celsius:"))

    f = (C*(9/5))+32

    k = 273.15+C
    print(f"Temperature in F:{f}")
    print(f"Temperature in K:{k}")
temperature()
