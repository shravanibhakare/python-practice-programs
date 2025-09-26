def check_pallindrome(obj):
	if type(obj) == int:
		obj = str(obj)
	b = obj[::-1]
	return b == obj
	
obj = input("Enter what you want to check for pallindrome: ")
result = check_pallindrome(obj)
if result:
	print("whatever you have entered is pallindrome")
else:
	print("the thing you entered is not pallindrome")
