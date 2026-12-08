import argparse
import secrets
import string


def generate_password(length: int = 12, use_digits: bool = True, use_symbols: bool = False) -> str:
    if length < 4:
        raise ValueError("Password length must be at least 4 characters.")

    pool = string.ascii_lowercase + string.ascii_uppercase
    if use_digits:
        pool += string.digits
    if use_symbols:
        pool += "!@#$%^&*()-_=+?"

    return "".join(secrets.choice(pool) for _ in range(length))


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a strong random password.")
    parser.add_argument("-l", "--length", type=int, default=12, help="Password length (default: 12)")
    parser.add_argument("--no-digits", action="store_true", help="Exclude numbers")
    parser.add_argument("-s", "--symbols", action="store_true", help="Include symbols")
    args = parser.parse_args()

    password = generate_password(
        length=args.length,
        use_digits=not args.no_digits,
        use_symbols=args.symbols,
    )
    print(password)


if __name__ == "__main__":
    main()
