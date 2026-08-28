import time
import hmac
import base64
import hashlib
import struct
import json
import urllib.request


EMAIL = "rabia.wajid.dev@gmail.com"

GIST_URL = "https://gist.github.com/Rabia-dev-123/fda47fa52a0605661120b76973bc1fca"


def generate_totp(secret):
    timestep = int(time.time() / 30)

    counter = struct.pack(">Q", timestep)

    hmac_digest = hmac.new(
        secret.encode(),
        counter,
        hashlib.sha512
    ).digest()

    offset = hmac_digest[-1] & 0x0F

    binary = struct.unpack(
        ">I",
        hmac_digest[offset:offset + 4]
    )[0] & 0x7FFFFFFF

    otp = binary % (10 ** 10)

    return str(otp).zfill(10)


def main():
    secret = EMAIL + "HENNGECHALLENGE004"

    password = generate_totp(secret)

    payload = {
        "github_url": GIST_URL,
        "contact_email": EMAIL,
        "solution_language": "python"
    }

    json_data = json.dumps(payload).encode("utf-8")

    credentials = f"{EMAIL}:{password}"

    encoded_credentials = base64.b64encode(
        credentials.encode("utf-8")
    ).decode("utf-8")

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Basic {encoded_credentials}"
    }

    request = urllib.request.Request(
        url="https://api.challenge.hennge.com/challenges/backend-recursion/004",
        data=json_data,
        headers=headers,
        method="POST"
    )

    try:
        with urllib.request.urlopen(request) as response:
            print(response.read().decode())

    except urllib.error.HTTPError as error:
        print("Status Code:", error.code)
        print(error.read().decode())

    except Exception as error:
        print(error)


if __name__ == "__main__":
    main()