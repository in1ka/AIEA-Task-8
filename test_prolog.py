from pyswip import Prolog

print("Running test_prolog.py")

prolog = Prolog()
prolog.consult("animals.pl")

query = "warm_blooded(dog)"
results = list(prolog.query(query))

print("Query:", query)

if results:
    print("Result: TRUE")
else:
    print("Result: FALSE")
