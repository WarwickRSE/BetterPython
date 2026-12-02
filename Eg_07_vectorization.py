import numpy as np

a1 = np.array([1, 2, 3, 4])
vec = np.vectorize(lambda x: x**2 + 2*x + 1)
res = vec(a1)
print(res)

import time

arr = np.arange(1_000_000)

# Loop
t1 = time.time()
loop_res = [x * 2 for x in arr]
t2 = time.time()

# Vectorized
t3 = time.time()
vec_res = arr * 2
t4 = time.time()

print("Loop Time:", t2 - t1)
print("Vectorized Time:", t4 - t3)

# .sum, mean, max, min, etc. are all vectorized operations