from cryptography.hazmat.primitives.serialization import load_ssh_public_key

with open("id_rsa.pub", "rb") as f:
    key = load_ssh_public_key(f.read())

numbers = key.public_numbers()

print("e =", numbers.e)
print("n =", numbers.n)
