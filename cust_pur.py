# Program 4

shoe = input("Enter first product name: ")
p1 = int(input("Enter its price: "))

clothes = input("Enter second product name: ")
p2 = int(input("Enter its price: "))

smartphone = input("Enter third product name: ")
p3 = int(input("Enter its price: "))

watch = input("Enter fourth product name: ")
p4 = int(input("Enter its price: "))

speaker = input("Enter fifth product name: ")
p5 = int(input("Enter its price: "))

total = p1 + p2 + p3 + p4 + p5

print("------- Shopping Details -------")
print(shoe, ":", p1)
print(clothes, ":", p2)
print(smartphone, ":", p3)
print(watch, ":", p4)
print(speaker, ":", p5)
print("Total purchase amount:", total)
