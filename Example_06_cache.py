from functools import lru_cache
from timeit import default_timer as timer
import time

@lru_cache(maxsize=0)
def fibonacci(n):
    """A simple recursive implementation of the Fibonacci sequence."""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# @lru_cache(maxsize=128)
def long_computation(x):
    # Simulate a long computation by sleeping for 1 second
    time.sleep(1)
    return x * x

#ENTRY POINT
if __name__ == "__main__":
    # In this example we will use the 'lru_cache' decorator from the
    # 'functools' module to apply memoization for improving performance.

    # What is memoization?
    # A common optimisation technique that stores the results of expensive
    # function calls in memory
    # and returns the stored (or "cached") result when the same function is
    # called again with the same inputs.

    # Let's time the long_computation function while calling it multiple times
    # with the same input.
    # If you run the code as it is, it should take just over 5 seconds to
    # complete.
    # Add the cache-decorator to the long_computation function by uncommenting
    # the line above its definition and
    # run the code again. It should now take only a little over 1 second to
    # complete.

    start = timer()
    for _ in range(5):
        print(long_computation(5))
    end = timer()
    print(
        f"Time taken to run the long_computation 5 times:" 
        f"{end - start:.4f} seconds"
    )

    # NOTE: The price we are paying for this performance improvement is that
    # we are using more memory.
    # If the computation is called with a large number of different inputs,
    # the cache can grow very large and use a lot of memory.
    # The 'maxsize' parameter of the 'lru_cache' decorator can be used to
    # limit the number of results that are cached.

    # NOTE: Memoization can only safely be used with pure functions 
    # (functions without side effects).
    # If you are unfamiliar with the concept of pure functions, you can find 
    # more details in Example_06A_pure_functions.py.

    # Recursive functions are often good candidates for memoization since this
    # makes it more likely that the same function will be called
    # multiple times with the same inputs. The Fibonacci sequence is a classic
    # example of this: The next element of the Fibonacci sequence
    # is the sum of the two previous elements (see the function definition
    # above).

    # We can use the .cache_info() method to find out how the cache is being
    # used. It will print the following information:
    # hits: The number of times a cached result was returned.
    # misses: The number of times a new result was computed and added to the
    # cache.
    # maxsize: The maximum number of results that can be cached.
    # currsize: The current number of results in the cache.

    # Call the fibonacci function with a few different inputs (for example,
    # for all integers from 0 to 9) and
    # add a print statement to print fibonacci.cache_info() at the end.
    # The maxsize of the cache was set to 0 above, so you should see that the
    # cache is not actually being used.
    # What happens if you change maxsize to 2 or 3? What happens if you change
    # it to 128?
    # Write your code below.
    




 