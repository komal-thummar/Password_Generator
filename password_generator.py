import secrets
import string


def generate_password(length, use_upper=True, use_lower=True,
                      use_digits=True, use_symbols=True):
    """Generate a cryptographically secure password."""
    if not isinstance(length, int):
        raise TypeError("Password length must be an integer.")
    if length < 4 or length > 128:
        raise ValueError("Password length must be between 4 and 128.")

    groups = []
    if use_upper:
        groups.append(string.ascii_uppercase)
    if use_lower:
        groups.append(string.ascii_lowercase)
    if use_digits:
        groups.append(string.digits)
    if use_symbols:
        groups.append("!@#$%^&*()-_=+[]{};:,.?/")

    if not groups:
        raise ValueError("Select at least one character type.")
    if length < len(groups):
        raise ValueError(
            f"Length must be at least {len(groups)} for the selected character types."
        )

    # Include at least one character from every selected group.
    password_chars = [secrets.choice(group) for group in groups]
    all_chars = "".join(groups)
    password_chars.extend(
        secrets.choice(all_chars) for _ in range(length - len(password_chars))
    )

    # Securely shuffle the characters.
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def password_strength(password):
    """Return a simple strength label based on length and character variety."""
    if not password:
        return "Not generated"
    score = sum([
        any(c.islower() for c in password),
        any(c.isupper() for c in password),
        any(c.isdigit() for c in password),
        any(not c.isalnum() for c in password),
        len(password) >= 12,
        len(password) >= 16,
    ])
    if score <= 2:
        return "Weak"
    if score <= 4:
        return "Medium"
    return "Strong"
