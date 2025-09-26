
data = {  'Gfg' : {"a" : 7, "b" : 9, "c" : 12},
	'is' : {"a" : 15, "b" : 19, "c" : 20}, 
	'best' :{"a" : 5, "b" : 10, "c" : 2}}
temp = 'a'
index = [subjects[temp] for subjects in data.values() if temp in subjects.keys()]
print(str(index))

