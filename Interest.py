principle=0

rate=0

time=0

while principle<=0:
    principle=float(input("Enter principle:-"))
    if principle<=0:
        print("Principle can't be less than or equal to zero")

while rate<=0:
    rate=float(input("Enter rate:-"))
    if rate<=0:
        print("Rate can't be less than or equal to zero")

while time<=0:
    time=int(input("Enter time in year:-"))
    if principle<=0:
        print("Time can't be less than or equal to zero")


interest=(principle*rate*time)/100
print(f"Your interest is:-{interest}")

new_interest=interest+principle

print(f"Your total ammount is:-{new_interest}")