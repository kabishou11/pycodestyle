#: E115
def method(arg):
    if not arg:
        return "arg is false"
# Will return true on truthy
    return "arg is true"
#: Okay
def method(arg):
    if not arg:
        return "arg is false"
    # Will return true on truthy
    return "arg is true"
