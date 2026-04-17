# this file is to test the RSA decrypthion algorithm in python
# Final implementation will be in c++

import math

# key generation step
p = 57 
q = 61
n = p * q
phi = (p - 1) * (q - 1)
e = 19
# (d * e) mod phi = 1
d = pow(e, -1, phi)

cipher = 1234
