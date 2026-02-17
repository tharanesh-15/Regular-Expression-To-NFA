# NFA for regex (ab)*

regex = input("Enter regular expression: ")

# States
q0 = 0   # start
q1 = 1
q2 = 2
q3 = 3   # final

print("\nNFA Representation")
print("Start State:", q0)
print("Transitions:")
print(f"{q0} --ε--> {q1}")
print(f"{q1} --a--> {q2}")
print(f"{q2} --b--> {q1}")
print(f"{q1} --ε--> {q3}")
print("Final State:", q3)
