def validate_length(length, use_upper, use_digits, use_symbols):
    min_length = 1  # base (lowercase always included)

    if use_upper:
        min_length += 1
    if use_digits:
        min_length += 1
    if use_symbols:
        min_length += 1

    if length < min_length:
        return False, f"Minimum length should be {min_length} for selected options."

    return True, ""


def check_strength(password):
    score = 0

    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(not c.isalnum() for c in password):
        score += 1
    if len(password) >= 12:
        score += 1

    if score <= 2:
        return "Weak", "red"
    elif score == 3 or score == 4:
        return "Medium", "orange"
    else:
        return "Strong", "green"