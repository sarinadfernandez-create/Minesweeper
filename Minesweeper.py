'''

Name: Sarina Fernandez-Grinshpun
Date: 10/17/2022
'''
import random
import math


print("\U0001F4A3 WELCOME TO MINESWEEPER \U0001F4A3")
def start():
	#sc is the variable that counts the number of checked squares. The sc stands for square count. This will help determine when to run the youwin() function
	global sc, gb, ms, user_list, zerolist, x, y, xmax, ymax
	sc = 0
	#This while true part checks that the input values are integers
	#My dad helped me with the while True try except function by showing me how to write it.
	while True:
		#c is just a variable counting the number of bombs placed in the board so that it matches with the user input
		#user_pref is where the player inputs their preferences for game board size and mines placed
		user_pref=input("\nEnter your x and y dimentions as well as the number of mines on your board separated by a space. Please do not make your board larger than 10*10 or smaller than 2*2, and make sure your number of bombs is less than spaces on the board.\n\n")
		#User_list serves to turn the player input into a list so that the game board x and y and the number of bombs can be seperated and used.

		user_list = user_pref.split(" ")
		#ms is the two d list for the solution board. Each spot on the board starts at zero and is either increased when a bomb is placed next to it, or turned into a bomb
		try:
			#this loop prevents an index error by setting a boundary for the number of preferences
			if len(user_list)>2:
				#bmax is the number of bombs. I made variables for these so that I could check that they were integers before 
				bmax=int(user_list[2])
				xmax=int(user_list[0])
				ymax=int(user_list[1])
				break
			else:
				input_error()
		except  ValueError:
			print("please enter only integers")
	
	#ms is the minesweeper solution board, it generates bombs and also has all the values for each location
	ms = [[0 for x in range(xmax+2)] for y in range(ymax+2)]
	
	#gb is the game board
	gb = [['  ' for x in range(xmax+2)] for y in range(ymax+2)]

	#the next few lines of code represent any values I do not want to accept. For example, there are limits around how big the board can be and also how many bombs can be on a board. This also prevents errors if the person types a number of bombs that doesn't fit in the board size.
	if int(xmax)>10 or int(xmax)<2:
		input_error()
	elif int(ymax)>10 or int(ymax)<2:
		input_error()
	elif int(bmax)>=(int(user_list[0])*int(user_list[1])) or int(bmax)<1:
		input_error()
	else:
		pass

	#the following two for loops place something other than 0 in the gutter to prevent problems later in the code

	#this for loop sets the top and bottom rows (gutters) in the solution board and the playing board to -10
	for r in range(len(ms)):
		ms[r][0]=-10
		ms[r][-1]=-10
		gb[r][-1]=-10
		gb[r][0]=-10
	#this for loop sets the leftmost and rightmost columns (gutters) in the solution board and the playing board to -10
	for r in range(len(ms[0])):
		ms[0][r]=-10
		ms[-1][r]=-10
		gb[0][r]=-10
		gb[-1][r]=-10

	#this generates mines c times, with c being the number of mines the user asked to place.
	for c in range(0,(int(user_list[2]))):
		#the mine_placing() function can be found down below, but its main purpose is to find empty coordinates to put the bomb in.
		mine_placing()
		#after mine_placing() has established good coordinates, the next line of code places the mine in those predetermined coordinates.
		ms[y][x]="*"

		#This next for loop and nested for loop serves to increase the number value of each bombs' 8 surrounding squares by 1. It also makes sure not to increase the number of a square that contains a mine, as that would cause the program to go nuts.
		for row in range(x-1,x+2):
			for col in range(y-1,y+2):
				if ms[col][row] != '*':
					ms[col][row]+=1
	#this is just for aesthetics
	print("\n\n")

	#this row prints out the gameboard excluding the gutters
	for row in gb[1:-1]:
		print(*row[1:-1], sep=" | ")
		#this calculation makes sure that the length of the row dividers remains correct no matter what dimensions the player enters.
		print("-"*((int(user_list[0]))*4+5))

#this guess function executes every time you have to input a coordinate guess
def guess():
	global sc, gb, ms, user_list, zerolist, ug
	#This while true prevents both value errors and index errors
	while True:
		u_g=input("please type the x and y coordinates of your guess separated by a space. If you want to flag a location add f at the end of your guess. Ex(1 1 f, or 1 1)\n")
		ug=u_g.split(" ")
		#the line below counts the number of space-separated values the user has entered, it helps figure out if the person wants to flag or check a square.
		results_count = len(ug)
		try:
			yg=int(ug[1])
			xg=int(ug[0])
			break
		except (ValueError,IndexError):
			print("please make sure you have followed the directions")

	if yg<1 or yg>int(user_list[1]):
		print("this guess is outside the parameters of your board, please guess again")
		guess()
	else:
		pass

	if xg<1 or xg>int(user_list[0]):
		print("this guess is outside the parameters of your board, please guess again")
		guess()
	else:
		pass
	#This is if the user wants to plant a flag
	if results_count==3:
		# the following if statement checks that the uesr typed an f for flag and not something by accident
		if ug[2] == "f":
			# the following if statement checks if a flag has already been placed in the coordinates the user is entering. If the place is already flagged, the program unflags it, if it isn't flagged, the program flags it.
			if gb[yg][xg]=='\U0001F3C1':
				gb[yg][xg]="  "
			else:
				gb[yg][xg]='\U0001F3C1'
		else: 
			print("not an acceptable input, please try again")
			guess()
	#This is if the user wants to check a square.
	elif results_count==2:
		#This part checks if the user has already checked the square or not.
		if gb[yg][xg]==str(ms[yg][xg])+" ":
			print("you have already cleared this box")
		else:
			#This is where zero checking starts, the if part is if you uncheck a zero square, the else is if it is just a normal value
			if ms[yg][xg]==0:
				gb[yg][xg]="0 "
				#The sc function goes up by one for every time a square is unchecked.
				sc+=1
				#This is the zero checking function that is based off of the x and y coordinate the user checks.
				zerochecking(xg,yg)
			#This following elif and else statement is to prevent users from guessing a plot that is off the board. By checking if the coordinates are empty, 
			else:
				gb[yg][xg]=str(ms[yg][xg])+" "
				#this also causes the sc count to go up by one
				sc+=1
	else:
		#this is if you type in the wrong thing
		print("please try again, those values are not acceptable.")
		guess()

	#this if statement is essentially if you check a square with a bomb in it you lose
	if gb[yg][xg]=='* ':
		gb[yg][xg]='\U0001F4A3'
		youlost()
	else:
		pass
	#This prints out the gameboard after every turn
	print("\n\n")
	for row in gb[1:-1]:
		print(*row[1:-1], sep=" | ")
		print("-"*((int(user_list[0]))*4+5))

	#This if statement is how you win. After each turn it looks at the sc value (amount of squares that have been checked) and checks if it is equal to the dimensions times each other (total squares in the game) and subtracts the number of bombs you placed.
	if sc==((int(user_list[0]))*(int(user_list[1]))-(int(user_list[2]))):
		youwon()
	else:
		pass
	guess()

def youlost():
	global sc, gb, ms, user_list, zerolist
	#This prints out the gameboard when you lose
	for row in gb[1:-1]:
		print(*row[1:-1], sep=" | ")
		print("-"*((int(user_list[0]))*4+5))
	#This allows you to play again without restarting the program
	response=input("oops! you hit a bomb, would you like to play again? yes or no?\n")
	if response=="yes":
		start()
	elif response=="no":
		quit()
	else:
		print("please type either yes or no")
		youlost()


def youwon():
	global sc, gb, ms, user_list, zerolist
	#This message pops up when you win.
	response=input("\U0001F38ACongrats! You got it!\U0001F38A\nWould you like to play again? Yes or no?\n")
	if response=="yes":
		start()
	elif response=="no":
		quit()
	else:
		print("please type either yes or no")
		youwon()

#This is the zero checking function that serves to unlock any numbers around zeros that you have checked and repeats when there is a zero next to a zero.
def zerochecking(xg, yg):
	global sc, gb, ms, user_list, zerolist, ug
	# These parameters allow the program to check the 8 squares around checked zeros
	for row in range(yg-1,yg+2):
		for col in range(xg-1,xg+2):
			#This is to make sure the program only continues when there is an unchecked zero in the surrounding squares.
			if ms[row][col]==0 and gb[row][col]=="  ":
				gb[row][col]="0 "
				sc+=1
				#by restarting the function with (col,row), rather than (xg,yg), the program recurses when it finds another zero around a zero.
				zerochecking(col,row)
			#This allows the program to also reveal the squares around shown zeroes.
			elif gb[row][col]=="  ":
				gb[row][col]=str(ms[row][col])+" "
				sc+=1
			else:
				pass
#This just runs when the user inputs the wrong thing and is called upon earlier in the code.
def input_error():
	print("this input is not acceptable, please try again")
	start()

#This function places a mine only in places that do not already have a mine.
def mine_placing():
	global ms,x,y
	y=random.randint(1,(int(user_list[1])))
	x=random.randint(1,(int(user_list[0])))
	while ms[y][x]=="*":
		y=random.randint(1,(int(user_list[1])))
		x=random.randint(1,(int(user_list[0])))

start()
guess()