import numpy as np
import time

def my_function(list_a, list_b):
    if len(list_a) != len(list_b):
        raise ValueError("Input lists must have the same length.")
    result = []
    for i in range(len(list_a)):
        result.append(list_a[i] * 2 + list_b[i] * list_a[i] + list_b[i] ** 5)
    return result

#ENTRY POINT
if __name__ == "__main__":
    # Loops are one of the most common culprits for slow code in Python.
    # Vectorization is a technique that can be used to improve the performance
    # of such code.
    # It refers to the practice of applying a single operation to an entire
    # array or
    # list of values, rather than iterating through the values one at a time.
    # Many Numpy functions are vectorized (i.e., they can operate on entire
    # arrays at once),
    # and are written in a lower-level compiled language avoiding typical
    # Python overheads
    # such as dynamic typing and runtime interpretation.

    # Let's look at a very simple example.
    # Create a large numpy array.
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

    print("Speedup:", (t2 - t1) / (t4 - t3))

    # Write an alternate implementation of my_function that uses vectorization
    # and compare the performance of the two implementations.


    # Numpy also provides a number of functions that can be used to perform
    # common operations on arrays, such as np.sum(), np.mean(), np.max(), etc.
    # These functions are also vectorized and can be used to improve the
    # performance of code that performs these operations on large arrays.
    # Let's look at a simple example of using np.sum() to compute the sum of
    # all elements in a large array.
    arr = np.random.rand(1_000_000)

    t1 = time.time()
    loop_res = 0
    for i in range(len(arr)):
        loop_res += arr[i]
    t2 = time.time()

    # Vectorized
    t3 = time.time()
    sum_res = np.sum(arr)
    t4 = time.time()

    print("Loop Time:", t2 - t1)
    print("Vectorized Time:", t4 - t3)

    print("Speedup:", (t2 - t1) / (t4 - t3))
