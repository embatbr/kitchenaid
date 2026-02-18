#!/usr/bin/env python3


import random, string, uuid

import click, clipboard


default_profile = {
    "length": 16
}

# TODO extract this to an external file, not committed (this one is just and example)
profiles = {
    "amazon": {
        "length": 32
    },
    "google": {
        "length": 24
    }
}


def read_profile(profile_name):
    if profile is None:
        return default_profile

    profile_name = profile_name.lower()
    
    if profile_name not in profiles.keys():
        return default_profile

    


@click.command()
@click.argument("profile", default=None)
def passgen(profile):
    if (profile is None) or (profile.lower() not in profiles.keys()):
        length = default_profile["length"]
    else:
        length = profiles[profile.lower()]["length"]

    hex_uuid = uuid.uuid4().hex
    uppers = string.ascii_uppercase
    specials = ''.join(random.choice("!@#$%&") for _ in range(10))

    all_chars = hex_uuid + uppers + specials
    password = ''.join(random.sample(all_chars, len(all_chars)))[:length]
    print("length:", length)

    clipboard.copy(password)
    print("Password generated and copied to the clipboard")


if __name__ == "__main__":
    passgen()
