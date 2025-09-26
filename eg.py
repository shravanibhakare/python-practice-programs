import random
def tic_tac_toe(p1, p2):
	ver, hor =0, 0;
	print("do you want to set grid?")
	choice = input().strip().lower()
	if choice == 'yes':
		hor = int(input("Horizontal:"))
		ver = int(input("vertical:"))
		display(hor, ver)
	else:
		hor,ver = 3,3
		display(3,3)
	board = [[" " for _ in range(ver)]for _ in range(hor)]	
	player_movs = []
	for 
def display(hor, ver):
	for _ in range(hor):
		print(" --- "*ver)
		print("|    "*(ver+1))
	print(" --- "*ver)
tic_tac_toe("shravani","anant")
