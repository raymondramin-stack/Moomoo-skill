"""Verify the futu-api SDK is installed and importable."""
import futu


def main() -> None:
    print(f"futu-api SDK version: {futu.__version__}")
    print("Note: connecting to the market requires the Futu/Moomoo OpenD gateway")
    print("to be running locally (default 127.0.0.1:11111).")


if __name__ == "__main__":
    main()
