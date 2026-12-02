from functools import wraps

def add_two_num(func):
    @wraps(func)
    def wrappers(a, b):
        result = a + b
        return func(result)   # ✅ call original function
    return wrappers


def absolute_difference(func):
    @wraps(func)
    def wrappers(a,b):
        result= abs(a-b)
        return func(result)
    return wrappers

@absolute_difference
def display_difference(result):
    print("Final result", result)


@add_two_num
def display_sum(result):
    print("Final Result:", result)


display_sum(4, 5)
display_difference(10,5)