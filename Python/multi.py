
print("==================================")
print(" Multiplication Table Generator!")
print("==================================")

num = int(input("Enter a number: "))
limit = int(input("Enter the limit: "))

print("\nMultiplication table")
print("--------------------")

for i in range(1, limit + 1):
    result = num * i
    print(num, "x", i, "=", result)

print("--------------------")
print("Thank you!")
