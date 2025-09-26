def second_large_and_small(l):
	if len(l)==0 :
		return "list is empty"
	if len(l)==1 :
		return l[0]
	maxm = l[0]
	second_max= l[0]
	minm = l[0]
	second_minm= l[0]
	for i in range(1,len(l)):
		if l[i] > maxm :
			second_max = maxm
			maxm = l[i]
			
		elif second_max < l[i] and maxm >l[i]:
			second_max = l[i]
		if l[i] < minm :
			second_minm = minm
			minm = l[i]
			
		elif second_minm < l[i] and minm >l[i]:
			second_minm = l[i]
	return second_max,second_minm
li = [23,34,45,54,77,66]
print("first is second large and second is second small", second_large_and_small(li) )



