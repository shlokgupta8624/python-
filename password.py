import random

charr = "zxcvbnmlkjhgfdsapoiuytrewqZXCVBNMASDFGHJKLPOIUYTREWQ"

length = int(input("enter length: "))

password = ""

for a in range(length):
    password += random.choice(charr)

print("Generated password:", password)
