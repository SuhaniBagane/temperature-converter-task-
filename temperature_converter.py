def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def celsius_to_kelvin(celsius):
    return celsius + 273.15

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

def kelvin_to_celsius(kelvin):
    return kelvin - 273.15

print("Temperature Converter")
print("1. Celsius to Fahrenheit & Kelvin")
print("2. Fahrenheit to Celsius")
print("3. Kelvin to Celsius")

choice = int(input("Enter your choice (1/2/3): "))

if choice == 1:
    celsius = float(input("Enter temperature in Celsius: "))
    print(f"{celsius}°C = {celsius_to_fahrenheit(celsius)}°F")
    print(f"{celsius}°C = {celsius_to_kelvin(celsius)}K")
elif choice == 2:
    fahrenheit = float(input("Enter temperature in Fahrenheit: "))
    print(f"{fahrenheit}°F = {fahrenheit_to_celsius(fahrenheit)}°C")
elif choice == 3:
    kelvin = float(input("Enter temperature in Kelvin: "))
    print(f"{kelvin}K = {kelvin_to_celsius(kelvin)}°C")
else:
    print("Invalid Choice!")
