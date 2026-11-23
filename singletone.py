initialize=ennu paranjaal oru object-inu avashyamaya values set cheythu ready aakkuka ennanu.

Initialization= ennu paranjaal oru object create cheyyumbol athinu initial values koduthu ready aakkunna process aanu.

# Initialize → ready aakkuka (verb)
# Initialization → ready aakkunna process (noun)

# __new__() → Object create cheyyunnu.
# __init__() → Object initialize cheyyunnu

SINGLETONE=oru class-il ninnu ethra thavana object create cheythaalum same object thanne return cheyyum.

# eg:
class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)

        return cls._instance


a = Singleton()
b = Singleton()

print(a is b) #is ennu parayunnathu two variables same object aano ennu check cheyyunnu.

# a = Singleton()
# - _instance initially None aanu.
# - Condition True aakunnu.
# - First object create cheyyunnu.
# - Object a-yil store aakunnu

# b = Singleton()
# - _instance-il already object undu.
# - Condition False aakunnu.
# - New object create cheyyunnilla.
# - Same object b-yilum store aakunnu

# super().__new__(cls) → Singleton class-inte new object create cheyyunnu.
# Singleton → Class
# super().__new__(cls) → Object create cheyyunnu.
# a, b → Object-ne refer cheyyunna variables.
# is → Randum same object aano ennu check cheyyunnu.

# super() ennu paranjaal parent class-ilulla methods access cheyyaan use cheyyunna function aanu