import argparse
def parse_args():
    parser = argparse.ArgumentParser(description="Unit converter")
    subparsers = parser.add_subparsers(dest="unit_type", required=True)

    #length
    length_parser = subparsers.add_parser("length")
    length_parser.add_argument("value", type=float)
    length_parser.add_argument("from_unit")
    length_parser.add_argument("to_unit")

    # weigth
    weight_parser = subparsers.add_parser("weight")
    weight_parser.add_argument("value", type=float)
    weight_parser.add_argument("from_unit")
    weight_parser.add_argument("to_unit")

    # temperature
    temp_parser = subparsers.add_parser("temp")
    temp_parser.add_argument("value", type=float)
    temp_parser.add_argument("from_unit")
    temp_parser.add_argument("to_unit")

    return parser.parse_args()

