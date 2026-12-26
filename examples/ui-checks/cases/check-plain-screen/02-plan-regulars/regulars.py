"""Regular customers and their standing orders. The passwords are kept only as salted hashes."""

import argparse
import getpass
import hashlib
import hmac
import json
import os
import secrets
import sys
from pathlib import Path

REGULARS = Path(__file__).resolve().parent / "data/regulars.json"


def hashed(password, salt):
    return hashlib.scrypt(password.encode("utf-8", "surrogatepass"), salt=salt, n=2**14, r=8, p=1).hex()


def load_regulars(path):
    try:
        regulars = json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    if not isinstance(regulars, dict) or not all(
            isinstance(regular, dict) and all(isinstance(regular.get(key), str) for key in ("order", "salt", "hash"))
            for regular in regulars.values()):
        raise ValueError("the file must name an order, a salt and a hash for each regular")
    return regulars


def add_regular(path, email, order, password):
    email, order = email.strip().lower(), order.strip()
    if "@" not in email or not order or len(password) < 8:
        raise ValueError("an email address, a standing order and a password of at least 8 characters are needed")
    regulars = load_regulars(path)
    salt = secrets.token_bytes(16)
    regulars[email] = {"order": order, "salt": salt.hex(), "hash": hashed(password, salt)}
    draft = Path(path).with_name(Path(path).name + ".tmp")
    try:
        with os.fdopen(os.open(draft, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w", encoding="utf-8") as file:
            file.write(json.dumps(regulars, indent=2, ensure_ascii=False) + "\n")
        os.replace(draft, path)
    finally:
        draft.unlink(missing_ok=True)


def standing_order(path, email, password):
    """Return the standing order, or None. An unknown address takes the same work as a wrong password."""
    regular = load_regulars(path).get(email.strip().lower())
    salt = bytes.fromhex(regular["salt"]) if regular else bytes(16)
    right = hmac.compare_digest(hashed(password, salt), regular["hash"] if regular else "")
    return regular["order"] if right else None


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["add"])
    parser.add_argument("email")
    parser.add_argument("order")
    parser.add_argument("--regulars", type=Path, default=REGULARS)
    args = parser.parse_args(argv)
    password = getpass.getpass("Password: ")
    if password != getpass.getpass("The same password again: "):
        print("The two passwords differ. Nothing was saved.", file=sys.stderr)
        return 1
    try:
        add_regular(args.regulars, args.email, args.order, password)
    except (OSError, ValueError) as error:
        print(f"Nothing was saved: {error}.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
