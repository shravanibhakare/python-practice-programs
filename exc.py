"""age = 0
try:
	age=int(input("enter the age:"))
	age+=23
	print(age)
except(ValueError) as e :
	print("error occured:")
	print(dir(e))
	print(e)
finally:
	print("i dont know!")
	
print(age)"""
def countdown(n):
    while n > 0:
        yield n
        n -= 1

# Using the generator
for number in countdown(5):
    print(number)  # Output: 5, 4, 3, 2, 1

