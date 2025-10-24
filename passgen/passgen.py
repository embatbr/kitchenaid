import random, string, uuid

import clipboard


def genpass():
    hex_uuid = uuid.uuid4().hex
    uppers = string.ascii_uppercase
    specials = ''.join(random.choice("!@#$%&") for _ in range(10))

    all_chars = hex_uuid + uppers + specials
    password = ''.join(random.sample(all_chars, len(all_chars)))
    print("length:", len(password))

    clipboard.copy(password)


if __name__ == "__main__":
    genpass()
    print("Password generated and copied to the clipboard")
