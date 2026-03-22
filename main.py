import random

alphabet = "1234567890!%#&?_abcdefgehABCDEFGH"
password = int(input('какой длины будет пароль?'))
result = ""

for i in range(password):
    result += random.choice(alphabet)


print(result)