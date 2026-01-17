
from pint import UnitRegistry, DimensionalityError


ureg = UnitRegistry()


def convert_unit(
    value: float,
    from_unit: str,
    to_unit: str
) -> float:
    """
    Convert a value from one unit to another (length, weight, temperature, volume, speed, etc.).
    """
    # Normalize and map common abbreviations to pint's canonical names
    unit_map = {
        # Temperature
        'c': 'degC',
        'celsius': 'degC',
        'centigrade': 'degC',
        'f': 'degF',
        'fahrenheit': 'degF',
        'k': 'kelvin',
        'kelvin': 'kelvin',
        # Length / distance
        'km': 'kilometer',
        'mile': 'mile',
        'm': 'meter',
        'cm': 'centimeter',
        'inch': 'inch',
        # Weight / mass
        'kg': 'kilogram',
        'g': 'gram',
        'lb': 'pound',
        'pound': 'pound',
        # Volume
        'l': 'liter',
        'liter': 'liter',
        'gallon': 'gallon',
        # Speed
        'kmh': 'km/h',
        'km/h': 'km/h',
        'mph': 'mile / hour',
    }

    try:
        from_unit = from_unit.lower().strip()
        to_unit = to_unit.lower().strip()

        # Apply mapping if the unit is in our friendly aliases
        from_unit = unit_map.get(from_unit, from_unit)
        to_unit = unit_map.get(to_unit, to_unit)

        quantity = value * ureg(from_unit)
        result = quantity.to(to_unit)
        return float(result.magnitude)

    except AttributeError:
        raise ValueError(f"Unknown unit: '{from_unit}' or '{to_unit}'. Check spelling or use standard abbreviations (e.g., 'km', 'mile', 'celsius', 'fahrenheit').")
    except DimensionalityError:
        raise ValueError(f"Incompatible units: cannot convert '{from_unit}' to '{to_unit}'. They must measure the same physical quantity.")
    except Exception as e:
        raise ValueError(f"Conversion failed: {str(e)}. Try common units like 'km', 'mile', 'kg', 'lb', 'celsius', 'fahrenheit', 'liter', 'gallon'.")