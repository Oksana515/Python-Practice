import string
import secrets

punctuation = '!@#$()-'
numbers = '0123456789'
small_letters = string.ascii_lowercase
big_letters = string.ascii_uppercase

while True:
    answer_about_symbols = input(
        'Do you want your password with special symbols or not? (1 - yes, 2 - no): '
    )
    if answer_about_symbols not in ['1', '2']:
        print("Please enter a valid answer")
        continue

    use_symbols = answer_about_symbols == '1'
    all_chars = list(
        big_letters + small_letters + numbers + (punctuation if use_symbols else "")
    )
    break

def password_generator():
    while True:
        num_of_symbols = input("How long should the password be? ")
        if not num_of_symbols.isdigit():
            print("Please enter a valid number")
            continue

        num_of_symbols = int(num_of_symbols)
        if num_of_symbols < 4:
            print("Password must be at least 4 characters long")
            continue

        break

    # guarantee required characters
    password_chars = [
        secrets.choice(big_letters),
        secrets.choice(small_letters),
        secrets.choice(numbers),
    ]

    if use_symbols:
        password_chars.append(secrets.choice(punctuation))

    # fill the rest
    for i in range(num_of_symbols - len(password_chars)):
        password_chars.append(secrets.choice(all_chars))

    # shuffle the result
    secrets.SystemRandom().shuffle(password_chars)

    # ensure first char is a letter
    if not password_chars[0].isalpha():
        for i, ch in enumerate(password_chars):
            if ch.isalpha():
                password_chars[0], password_chars[i] = password_chars[i], password_chars[0]
                break

    password = "".join(password_chars)
    return password

print(password_generator())


# Here’s what you’ve nailed:
#
# ✅ Input validation (only positive numbers allowed).
#
# ✅ Always includes uppercase, lowercase, number, and symbol.
#
# ✅ Uses secrets.choice for cryptographically secure randomness.
#
# ✅ Shuffles at the end so the guaranteed characters aren’t predictable.