# https://www.youtube.com/watch?v=tZki0M2Tc1s
# How does Python compress a string? Part 2
# We'll use the groupby function
#  to count how many chars
#  are consecutive.
from itertools import groupby
def rll_compress(s):
    compressed = ""
    for char, group in groupby(s):
        count = len(list(group))
        if count == 1:
            compressed += char
        else:
            compressed += char + str(count)
    return compressed
# Let's test our function.
# Is the result longer than
# the original string?
test = "aabcccdeeeefggggg"
result = rll_compress(test)
print(f"Compressing {test}")
print(f"result is {result}")
print(f"{len(test)} chars compressed to {len(result)} chars")
# Let's test our function.
#  with a single character.
# Is the result shorter than
# the original string?
test = "X"
result = rll_compress(test)
print(f"Compressing {test}")
print(f"result is {result}")
print(f"{len(test)} chars compressed to {len(result)} chars")
# Let's test our function.
#  with no repeated characters.
#  Is the result shorter than
# the original string?
test = "abcdefghijklmn"
result = rll_compress(test)
print(f"Compressing {test}")
print(f"result is {result}")
print(f"{len(test)} chars compressed to {len(result)} chars")
# So, we see that this 
#  compressing strategy
#  works best on repeated 
#  single characters.
# Our algorithm is limited.
