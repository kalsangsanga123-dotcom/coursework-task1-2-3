import base64
import urllib.parse
import binascii


def demo_base64():
    data = b"SecureFile123!"
    encoded = base64.b64encode(data).decode("ascii")
    decoded = base64.b64decode(encoded.encode("ascii")).decode("utf-8")
    print("=== Base64 Demo ===")
    print("Original bytes:", data)
    print("Base64 encoded:", encoded)
    print("Decoded back:", decoded)
    print()


def demo_hex():
    data = b"SecureFile123!"
    encoded = binascii.hexlify(data).decode("ascii")
    decoded = binascii.unhexlify(encoded.encode("ascii")).decode("utf-8")
    print("=== Hex Demo ===")
    print("Original bytes:", data)
    print("Hex encoded:", encoded)
    print("Decoded back:", decoded)
    print()


def demo_url_encoding():
    value = "name=Asha & club=Coding Club/Lab1"
    encoded = urllib.parse.quote(value, safe="")
    decoded = urllib.parse.unquote(encoded)
    print("=== URL Encoding Demo ===")
    print("Original:", value)
    print("Percent-encoded:", encoded)
    print("Decoded back:", decoded)
    print()


def show_encoding_is_not_encryption():
    secret = "admin:password123"
    encoded = base64.b64encode(secret.encode("utf-8")).decode("ascii")
    recovered = base64.b64decode(encoded.encode("ascii")).decode("utf-8")
    print("=== Encoding Is Not Encryption ===")
    print("Sensitive value:", secret)
    print("Base64 form:", encoded)
    print("Recovered instantly:", recovered)
    print("Conclusion: Base64 hides formatting issues, not meaning.")
    print()


if __name__ == "__main__":
    demo_base64()
    demo_hex()
    demo_url_encoding()
    show_encoding_is_not_encryption()