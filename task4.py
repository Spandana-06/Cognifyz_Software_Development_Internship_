# Task 4: Temperature Converter Program

# function to convert celsius to fahrenheit
def c_to_f(c):
    return (c * 9/5) + 32

# function to convert fahrenheit to celsius
def f_to_c(f):
    return (f - 32) * 5/9


print("Temperature Converter")
print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

choice = input("Choose an option (1 or 2): ")

# converting Celsius to Fahrenheit
if choice == "1":
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = c_to_f(celsius)
    print(f"{celsius}°C is equal to {fahrenheit:.2f}°F")

# converting Fahrenheit to Celsius
elif choice == "2":
    fahrenheit = float(input("Enter temperature in Fahrenheit: "))
    celsius = f_to_c(fahrenheit)
    print(f"{fahrenheit}°F is equal to {celsius:.2f}°C")

# for invalid choice
else:
    print("Invalid option. Please select 1 or 2.")

