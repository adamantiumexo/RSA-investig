# this file is to test the RSA decrypthion algorithm in python
# Final implementation will be in c++

import math
import encrypter
# key generation step

phi = (p - 1) * (q - 1)
e = 19
# (d * e) mod phi = 1
d = pow(e, -1, phi)

ciphertext = 1234

# decryption step
# plaintext = (ciphertext^d) mod n
plaintext = pow(ciphertext, d, n)

print(plaintext)

