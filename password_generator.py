import argparse
import secrets
import string


def generate_password(length=16, exclude_ambiguous=False):
    if length < 4:
        raise ValueError("Password length must be at least 4")

    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = "!@#$%^&*()-_=+"

    if exclude_ambiguous:
        ambiguous = set("Il1O0")
        lowercase = "".join(char for char in lowercase if char not in ambiguous)
        uppercase = "".join(char for char in uppercase if char not in ambiguous)
        digits = "".join(char for char in digits if char not in ambiguous)
        symbols = "".join(char for char in symbols if char not in ambiguous)

    groups = [lowercase, uppercase, digits, symbols]
    if any(not group for group in groups):
        raise ValueError("Character options cannot exclude every character in a group")

    password = [secrets.choice(group) for group in groups]
    all_characters = "".join(groups)
    password.extend(secrets.choice(all_characters) for _ in range(length - len(password)))

    for index in range(len(password) - 1, 0, -1):
        swap_index = secrets.randbelow(index + 1)
        password[index], password[swap_index] = password[swap_index], password[index]

    return "".join(password)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate a cryptographically secure password."
    )
    parser.add_argument(
        "-l",
        "--length",
        type=int,
        default=16,
        help="password length (minimum: 4, default: 16)",
    )
    parser.add_argument(
        "-n",
        "--count",
        type=int,
        default=1,
        help="number of passwords to generate (default: 1)",
    )
    parser.add_argument(
        "-a",
        "--exclude-ambiguous",
        action="store_true",
        help="exclude characters that are easy to confuse",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    if args.count < 1:
        raise SystemExit("Count must be at least 1")

    try:
        for _ in range(args.count):
            print(generate_password(args.length, args.exclude_ambiguous))
    except ValueError as error:
        raise SystemExit(str(error))


if __name__ == "__main__":
    main()
