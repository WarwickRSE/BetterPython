# The following functions do the same thing, but one is pure and the other is
# not.
def reverse_list1(l):
    return l[::-1]

def reverse_list2(l):
    l[:] = l[::-1]
    return l