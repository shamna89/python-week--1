decorator

is a function that modifies or extends the behaviour
of another function without changing its original code.

# eg:
def welcome():
    print("Welcome")

welcome() #=welcome

# Ippo namukku welcome() function execute cheyyunnathinu munpum
# sheshavum extra messages print cheyyanam.Athinu decorator use cheyyaam.

def my_decorator(func): #Ivide my_decorator enna function create cheythu.

    def wrapper():
        print("Before function execution")

        func()

        print("After function execution")

    return wrapper


@my_decorator
def welcome():
    print("Welcome")


welcome()

=#Before function execution
# Welcome
# After function execution

Ivide wrapper() enna oru inner function create cheythu.

Ithil 3 കാര്യങ്ങൾ nadakkunnu:
- First: Before function execution print cheyyunnu.
- Second: func() vazhi original function execute cheyyunnu.
- Third: After function execution print cheyyunnu.