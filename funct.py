#*import math
#def sqrt(x):
#	return math.sqrt(x)


#print(sqrt(25))
def determineposint(num):
	if(num < 0):
		return False
	elif (type(num) == float  ): #elif(num%1 !=0)
		return False
	else:
		return True
b = determineposint(23.0) #should return wip but not working for this
if(b == False):
	print("enter the valid positive integers")
else:
	print("work in progress")
