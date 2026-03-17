
temperature = float(input("Enter the temperature value: "))
unit = input("Enter the unit (C for Celsius, F for Fahrenheit, K for Kelvin): ").upper()

if unit == "C":
    
    fahrenheit = (temperature * 9/5) + 32
    kelvin = temperature + 273.15

    print("Temperature in Fahrenheit:", fahrenheit)
    print("Temperature in Kelvin:", kelvin)

elif unit == "F":
    
    celsius = (temperature - 32) * 5/9
    kelvin = celsius + 273.15

    print("Temperature in Celsius:", celsius)
    print("Temperature in Kelvin:", kelvin)

elif unit == "K":
    celsius = temperature - 273.15
    fahrenheit = (celsius * 9/5) + 32

    print("Temperature in Celsius:", celsius)
    print("Temperature in Fahrenheit:", fahrenheit)

else:
    print("Invalid unit entered. Please use C, F, or K.")