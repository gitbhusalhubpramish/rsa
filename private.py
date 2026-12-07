from math import gcd

p = int(input("Enter p: "))
q = int(input("Enter q: "))

e = 65537

n = p * q
phi = (p - 1) * (q - 1)

if gcd(e, phi) != 1:
    raise ValueError("e and phi are not coprime")

d = pow(e, -1, phi)

print("n =", n)
print("e =", e)
print("d =", d)

# Verify
print("Verification:", pow(pow(42, e, n), d, n) == 42)
