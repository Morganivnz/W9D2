import argparse
from src.rules import assess_diabetes_risk


def build_parser():
    parser = argparse.ArgumentParser(
        prog="diabetes-rule",
        description="Rule-based diabetes risk flagger (v1).",
        epilog="Example:\n  python -m src.app --age 30 --a1c 6.5 --symptoms yes",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--age", required=True, help="Age in years (e.g., 30)")
    parser.add_argument("--a1c", required=True, help="A1C value (e.g., 6.2)")
    parser.add_argument("--symptoms", required=True, help="Symptoms present? yes/no")
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    result = assess_diabetes_risk(args.age, args.a1c, args.symptoms)
    print(f"label={result['label']}")
    print(result["message"])


if __name__ == "__main__":
    main()
