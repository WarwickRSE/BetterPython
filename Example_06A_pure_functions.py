from functools import lru_cache
from SupplementaryCode.impure import reverse_list1, reverse_list2

# Example of a pure function
# Whenever you need the sum of two numbers, you can safely replace the
# computation with its result.
def add(a, b):
    return a + b

# Example of an impure function
def add_to_list(lst, value):
    lst.append(value)
    # Removing the return statement would make it more obvious to the user
    # that this function modifies the input list in place (which is a side
    # effect).
    # However, it illustrates that just because a function looks like it might
    # be a pure function from its signature, that does not mean it is.
    return lst

# This function is also impure.
# It has a side effect of printing to the console.
# Similarly, functions that read from or write to files, databases, or other
# external systems are also impure.
def add2(a, b):
    print(f"Adding {a} and {b}")
    return a + b

#ENTRY POINT
if __name__ == "__main__":
    # Caching can only safely be used with pure functions.
    # If you are unfamiliar with the concept of pure functions, we will
    # briefly explore it here.
    # A pure function has the following properties:
    # 1. It always produces the same output for the same input.
    # 2. It does not have any side effects (e.g., modifying global variables,
    # changing the state of an object, etc.).
    # 3. Any call to the function can be replaced with its output value
    # without changing the program's behavior.


    # Let's demonstrate that add_to_list is impure by printing the same list
    # before and after calling the function.
    my_list = [1, 2, 3]
    print("Before calling add_to_list:", my_list)
    my_new_list = add_to_list(my_list, 4)
    print("After calling add_to_list:", my_list)
    print("Returned list:", my_new_list)
    print()

    # If we call add2 several times with the same inputs, we observe that the
    # line "Adding {a} and {b}" is printed to the console each time.
    # What happens if you add the @lru_cache decorator to the add2 function?
    print("Calling add2 for the first time:")
    add2(3, 5)
    print("Calling add2 for the second time:")
    add2(3, 5)
    print("Calling add2 for the third time:")
    add2(3, 5)
    print() 
    

    # I have implemented two versions of a function that reverses a list
    # called reverse_list1 and reverse_list2.
    # Can you figure out which one is pure and which one isn't without looking
    # at the implementation?
    # What do you think is the most likely side effect of a sensible
    # implementation of a function that reverses a list?

    # Write your code below to determine which of the two functions is impure.
    # NOTE: It is much easier to show that a function is impure than to show
    # that it is pure.
    # For the purpose of this exercise, identify a side effect for one of the
    # functions and demonstrate
    # that the other version does not have the same side effect.
    # Once you have tried to identify which functions is impure, you can
    # scroll to the bottom of the file for an explanation.


























































# Take a look at the code in SupplementaryCode/impure.py. One of the functions
# simply returns the elements of the input list in reverse order, while the
# other function also assigns the reversed list to the input list. The latter
# function therefore modifies the input and is impure.