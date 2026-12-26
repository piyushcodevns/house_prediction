from temple import currentmodel
from ghat import ghatmodel

enter = input("Enter ghat/temple: ").lower().strip()

if enter in currentmodel[0]:
    print(currentmodel[1])

elif enter in ghatmodel[0]:
    print(ghatmodel[1])

else:
    print("Not found")
