import numpy as np
import cProfile
import pstats
import time

from numba import jit

from SupplementaryCode.planets import run as run_planets
from SupplementaryCode.planets_jit import run as run_planets_jit

# Function with nested loops (matrix multiplication) to demonstrate the
# performance improvement with JIT compilation.
def matrix_multiply(A, B):
    n = len(A)
    m = len(B[0])
    p = len(B)
    C = [[0] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            for k in range(p):
                C[i][j] += A[i][k] * B[k][j]
    return C

@jit
def matrix_multiply_jit(A, B):
    n = len(A)
    m = len(B[0])
    p = len(B)
    C = [[0] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            for k in range(p):
                C[i][j] += A[i][k] * B[k][j]
    return C

# A simple function without a jit decorator.
def a_function(x):
    return x * x

# Another simple function with a jit decorator that calls a function without a
# jit decorator.
@jit
def my_numba_function(x, y):
    return a_function(x) * y 

#ENTRY POINT
if __name__ == "__main__":
    # Just-In-Time (JIT) compilation is an approach that can be used to take
    # advantage of the speed of compiled codewhile writing the code in plain
    # Python. JIT compilers translate code into machine code at runtime and
    # cache it for future use, significantly speeding up repeated execution of
    # the same code.


    # In this example we will use Numba for just-in-time compilation.
    # Numba is a JIT compiler for Python that is best suited for code that use
    # NumPy arrays and functions, and loops (see
    # https://numba.readthedocs.io/en/stable/user/5minguide.html
    # for more information).

    # As a first example, we look at the performance of matrix multiplication
    # with JIT compilation.
    # Upon the first call to the function, the code is compiled and cached for
    # future use.
    # The timings should show that subsequent calls to the function are
    # significantly faster than the first call.
    for i in range(3):
        A = np.random.rand(200, 100)
        B = np.random.rand(100, 300)
        start = time.time()
        C = matrix_multiply(A, B)
        end = time.time()
        print(f"Run {i+1}: {end - start:.6f} seconds")
        start = time.time()
        C = matrix_multiply_jit(A, B)
        end = time.time()
        print(f"Run {i+1} (JIT): {end - start:.6f} seconds")


    # Bonus: compare the performance of JIT compiled code with a library
    # function (NumPy's matmul) that is already implemented in a compiled
    # language.
    # So which is the better option if a library function is available?

    # What happens if you call a function with a jit decorator that calls a
    # function without a jit decorator?
    # Uncomment the line below and run the script to find out.

    # my_numba_function(2, 3)

    # NOTE: If you are using an older version of Numba, the code runs without
    # any issues.
    # In that case, change the decorator to @jit(nopython=True) and try again.
    # You should now see an error message.

    # Explanation of the error:
    # Numba supports two compilation modes: nopython and object mode. In
    # recent versions, numba jit defaults to nopython mode.
    # In object mode, Numba falls back to using the Python interpreter for
    # unsupported features, which can lead to slower performance.
    # In nopython mode, the compiled function will run entirely without the
    # Python interpreter and the compiler will raise an error if it encounters
    # any unsupported features (such as custom code in plain Python (no jit
    # decorator), or, for example, pandas data structures).
    # nopython mode is more restrictive but typically results in better
    # performance.

    # Next we will revisit the planetary simulation from
    # Example_01_planets.py.
    # At the top of this file, two versions of the 'run' function are
    # imported: one from planets.py and one from planets_jit.py.
    # At the moment, they are identical.

    # You may remember from Example_01_planets.py that the 'pair_force'
    # function is the slowest part of the code.
    # Open the SupplementaryCode/planets_jit.py file and add
    # 'from numba import jit' at the top of the file and then add the @jit
    # decorator to the 'pair_force' function.
    # Then uncomment and run the code below to compare the performance of
    # the two versions of the planetary simulation.

    # start = time.time()
    # run_planets()
    # end = time.time()
    # print("Without JIT compilation: {:.3e} s".format(end-start))
    # start = time.time()
    # run_planets_jit()
    # end = time.time()
    # print("With JIT compilation: {:.3e} s".format(end-start))

    # Now, to see the full benefit of JIT compilation, add a second call to
    # the 'run_planets_jit' function and compare the timings of the first and
    # second call.
    # To increase the benefit of JIT compilation, you can also add the @jit
    # decorator to the 'integrate' function.
    # Repeat the timings to see the additional performance improvement.
    # Would it be possible to add the @jit decorator only to the 'integrate'
    # function and not the 'pair_force' function? Why or why not?

    # Next, use cProfile to profile the planetary simulation with JIT
    # compilation and compare the results with the profiling results from
    # Example_01_planets.py.
    # NOTE: Make sure to run the simulation at least once before profiling so
    # that the code is compiled and cached for future use.

    # Finally, what happens if you also add a jit decorator to the 'run'
    # function in planets_jit.py?
