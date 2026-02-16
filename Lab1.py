def menu():
    print("1. Meter to Kilometer")
    print("2. Kilometer to Meter")
    print("3. Centimeter to Meter")
    print("4. Meter to Centimeter")
    print("5. Exit")
    choice = input("Choose an option (1-5): ")
    return choice

def mtokm(m):
    return m/1000
def kmtom(km):
    return km * 1000
def centom(cm):
    return cm/100
def mtocen(cm):
    return cm * 100
while True:
    choice = menu()
    if choice == '5':
        print("Exiting the program.")
        break
    # Ask for value to convert
    value = float(input("Enter the value to convert: "))
    if choice == "1":
        print(f"{value} meters = {mtokm(value)} kilometers")
    elif choice == "2":
        print(f"{value} kilometers = {kmtom(value)} meters")
    elif choice == "3":
        print(f"{value} centimeters = {centom(value)} meters")
    elif choice == "4":
        print(f"{value} centimeters = {mtocen(value)} millimeters")
    else:
        print("Invalid choice! Please select a valid option (1-5).")
