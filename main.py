from cli.parser import parse_args
from services.unit_converter_service import UnitConverterService

def main():

    try:
        args = parse_args()
        service = UnitConverterService()

        result = service.convert(
            args.unit_type,
            args.value,
            args.from_unit,
            args.to_unit
        )

        print(result)
    
    except ValueError as e:
        print(f"Error: {e}")

    except Exception:
        print("Unexpected error occurred")

if __name__ == "__main__":
    main()