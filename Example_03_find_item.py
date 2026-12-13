import sys
from timeit import default_timer as timer
import numpy as np
import bisect

# A function to generate n_lists lists with n_elements random numbers in each
# list.
def generate_lists(n_elements = 10000000, n_lists = 1):
    lists = []
    for _ in range(n_lists):
        l = np.random.rand(n_elements)
        lists.append(l)
    return lists

# A naive implementation of a function that checks if a values is in a list.
def find_item(list, value):
    for i in range(len(list)):
        if list[i] == value:
            return True
    return False

# A function that uses the built-in 'in' operator to check if a value is in a
# list.
def find_in(list, value):
    return value in list

# A function using a binary search algorithm to check if a value is in a
# sorted list.
def find_bisect(list, value):
    return bisect.bisect_left(list, value)

#ENTRY POINT
if __name__ == "__main__":

    # Now that we know how to use cProfile to identify performance
    # bottlenecks, let's look at a few simple tricks
    # that can be used to improve performance.

    # If you identify a function that is taking a long time to run, two useful
    # questions to ask are:
    # 1. Am I using the right data structure for the job?
    # 2. Am I using the right algorithm for the job?
    # For common tasks, you do not need to figure out the answer yourself!
    # The best answer is often to use a solution somebody else has already
    # implemented and optimised.
    # For example, built-in functions and data structures or libraries and
    # frameworks that are optimized for specific tasks.
    # Under the hood, optimised libraries and built-in functions often use
    # code written in a lower-level compiled language.
    # So, even the best implementation in plain Python is likely to be slower.

    # In this example, we will look at the performance of different ways to
    # find whether an item is in a list.
    # Option 1: A simple for loop that iterates through the list and checks
    # each item.
    # Option 2: The built-in 'in' operator that checks if an item is in a
    # list.
    # Option 3: The built-in 'set' data structure that is optimised for fast
    # membership testing.
    # Option 4: The built-in 'bisect' module that implements an efficient
    # binary search algorithm for sorted lists.

    # A couple of questions to think about:
    # 1) Which of the above options would you expect to be the fastest?
    # 2) Option 3 requires converting the list to a set first and there is a
    # cost to that.
    # How many times would you need to search for an item in the list before
    # this is worthwhile?
    # 3) Option 4 requires the list to be sorted first and, again, there is a
    # cost to that.
    # How many times would you need to search for an item in the list before
    # this is worthwhile?

    try:
        # command line arguments
        # run 'python Example_03_find_item.py 100000 5 5' 
        # to use num_items=100000, num_reps=5, num_lists=5
        num_items = int(sys.argv[1])
        num_reps = int(sys.argv[2])
        num_lists = int(sys.argv[3]) 
    except:
        # default values if no command line arguments are provided
        num_items = 1000000
        num_reps = 10
        num_lists = 10

    print(
        "Using ", num_items, 
        "items averaged over ", num_reps, 
        "repititions and ", num_lists, 
        "lists"
    )
    
    
    # We generate n_lists with n_elements random numbers in each list.
    lists = generate_lists(num_items, num_lists)

    # From each list we will randomly select n_reps elements and then search
    # for them in the list.
    rel = [
        [l[np.random.randint(0, num_items)] for i in range(num_reps)] 
        for l in lists
    ]

    # We start by using a simple for loop to find a random element in an
    # unsorted list.
    print("Time to find a random element in an unsorted list using a for loop")
    start = timer()
    for i, l in enumerate(lists):
        for j in range(num_reps):
            v = find_item(l, rel[i][j])
    end = timer()
    print("Average time is ", (end-start)/(num_reps*len(lists)))
    print("")

    # Next, we will use the built-in 'in' operator to find a random element in
    # an unsorted list.
    # This will already be a significant improvement over the for loop
    # implementation.
    print(
        "Time to find a random element in an unsorted "
        "list using the 'in' operator"
    )
    start = timer()
    for i, l in enumerate(lists):
        for j in range(num_reps):
            v = find_in(l, rel[i][j])
    end = timer()
    print("Average time is ", (end-start)/(num_reps*len(lists)))
    print("")

    # Next, convert the to sets and compare the performance of the built-in
    # 'in' operator for sets with the built-in 'in' operator for lists.

    # start = timer()
    # sets = [set(l) for l in lists]
    # end = timer()
    # print("Average time to convert lists to sets is ",
    # (end-start)/len(lists))

    # For some useful information on sets see
    # https://sig-rpc.github.io/optimisation/python/set/
    
    # Add timings using find_in for sets here.

    # Next we will sort the lists.

    # start = timer()
    # for l in lists: l.sort()
    # end = timer()
    # print("Average time to sort the lists is ", (end-start)/len(lists))
    
    # Add timings here to compare find_bisect and find_in for sorted lists.