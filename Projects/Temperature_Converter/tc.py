def temperature_converter(temperature, unit):
    print("Welcome to the Temperature Converter!")
    print("================================")

    if unit == "C":
        fahrenheit = (temperature * 9 / 5) + 32
        kelvin = temperature + 273.15

        print(f"🔥 Fahrenheit: {fahrenheit:.2f} °F")
        print(f"❄️ Kelvin: {kelvin:.2f} K")

    elif unit == "F":
        celsius = (temperature - 32) * 5 / 9
        kelvin = celsius + 273.15

        print(f"🌡️ Celsius: {celsius:.2f} °C")
        print(f"❄️ Kelvin: {kelvin:.2f} K")

    elif unit == "K":
        celsius = temperature - 273.15
        fahrenheit = (celsius * 9 / 5) + 32

        print(f"🌡️ Celsius: {celsius:.2f} °C")
        print(f"🔥 Fahrenheit: {fahrenheit:.2f} °F")

    else:
        print(
            "Invalid unit! Please use 'C' for Celsius, 'F' for Fahrenheit, or 'K' for Kelvin."
        )


if __name__ == "__main__":
    try:
        temp_value = float(input("Enter the temperature value: "))
        temp_unit = (
            input("Enter the unit (C for Celsius, F for Fahrenheit, K for Kelvin): ")
            .strip()
            .upper()
        )
        temperature_converter(temp_value, temp_unit)
    except ValueError:
        print("Invalid input! Please enter a numeric value for temperature.")
