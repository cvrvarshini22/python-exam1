history = []   # store simple conversion results

def c_to_f(c):
    return (c * 9/5) + 32

def f_to_c(f):
    return (f - 32) * 5/9

def c_to_k(c):
    return c + 273

def k_to_c(k):
    return k - 273

def show_history():
    if not history:
        print("No history found!")
    else:
        for h in history:
            print(h)

while True:
    print("\n=== SIMPLE TEMPERATURE CONVERTER ===")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    print("4. Kelvin to Celsius")
    print("5. Show History")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        c = int(input("Enter Celsius: "))
        result = c_to_f(c)
        print("Fahrenheit =", result)
        history.append("C to F: " + str(c) + " = " + str(result))

    elif choice == 2:
        f = int(input("Enter Fahrenheit: "))
        result = f_to_c(f)
        print("Celsius =", result)
        history.append("F to C: " + str(f) + " = " + str(result))

    elif choice == 3:
        c = int(input("Enter Celsius: "))
        result = c_to_k(c)
        print("Kelvin =", result)
        history.append("C to K: " + str(c) + " = " + str(result))

    elif choice == 4:
        k = int(input("Enter Kelvin: "))
        result = k_to_c(k)
        print("Celsius =", result)
        history.append("K to C: " + str(k) + " = " + str(result))

    elif choice == 5:
        show_history()

    elif choice == 6:
        print("BYE BYE !!!!...")
        break

    else:
        print("Invalid Choice! Try again.")
