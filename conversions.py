def length(value, from_u, to_u):
    units = {
        "m": 1,
        "km": 1000,
        "cm": 0.01,
        "inch": 0.0254,
        "ft": 0.3048
    }
    if from_u not in units or to_u not in units:
        return "Invalid unit"
    return value * units[from_u] / units[to_u]


def temperature(value, from_u, to_u):
    # Convert to Celsius first
    if from_u == "F":
        celsius = (value - 32) * 5/9
    elif from_u == "K":
        celsius = value - 273.15
    elif from_u == "C":
        celsius = value
    else:
        return "Invalid unit"

    # Convert from Celsius to target
    if to_u == "C":
        return celsius
    elif to_u == "F":
        return celsius * 9/5 + 32
    elif to_u == "K":
        return celsius + 273.15
    else:
        return "Invalid unit"
