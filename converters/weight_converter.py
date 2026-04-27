class WeightConverter:
    WEIGHT_FACTORS = {
        "mg": 0.000001,
        "g": 0.001,
        "kg": 1,
        "lb": 0.453592,
        "oz": 0.0283495
    }
    @staticmethod
    def convert(value, from_unit, to_unit):
        value_in_kg = value * WeightConverter.WEIGHT_FACTORS[from_unit]
        result = value_in_kg / WeightConverter.WEIGHT_FACTORS[to_unit]
        return round(result, 2)


    @staticmethod
    def get_units():
        return WeightConverter.WEIGHT_FACTORS.keys()