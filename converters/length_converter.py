class LengthConverter:    
    LENGTH_FACTORS = {
        "mm": 0.001,
        "cm": 0.01,
        "m": 1,
        "km": 1000,
        "inch": 0.0254,
        "yard": 0.9144,
        "mile": 1609.34,
    }

    @staticmethod
    def convert(value, from_unit, to_unit):
        value_in_meters = value * LengthConverter.LENGTH_FACTORS[from_unit]
        result = value_in_meters / LengthConverter.LENGTH_FACTORS[to_unit]
        return round(result, 2)
    @staticmethod
    def get_units():
        return LengthConverter.LENGTH_FACTORS.keys()