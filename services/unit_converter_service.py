from converters.length_converter import LengthConverter
from converters.weight_converter import WeightConverter
from converters.temperature_converter import TempConverter


class UnitConverterService:
    def __init__(self):
        self._converters = {
            "length" : LengthConverter(),
            "weight" : WeightConverter(),
            "temp" : TempConverter(),
        }
        

    def convert(self, unit_type, value, from_unit, to_unit):
        try:
            converter = self._converters[unit_type]
        except KeyError:
            raise ValueError(f"Unsupported unit type: {unit_type}")
        
        return converter.convert(value, from_unit, to_unit)