class TempConverter:
    to_kelvin = {
        "c": lambda x: x + 273.15,
        "f": lambda x: (x - 32)* 5/9 + 273.15,
        "k": lambda x: x
    }

    from_kelvin = {
        "c": lambda x: x - 273.15,
        "f": lambda x: x * 9/5 - 459.67,
        "k": lambda x: x
    }
    @staticmethod
    def convert(value, from_unit, to_unit):
        kelvin = TempConverter.to_kelvin[from_unit](value)
        result = TempConverter.from_kelvin[to_unit](kelvin)
        return round(result, 2)

    
    @staticmethod
    def get_units():
        return TempConverter.to_kelvin.keys()