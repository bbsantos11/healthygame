import pgzrun,random, pyautogui
print(pyautogui.size())
WIDTH,HEIGHT=pyautogui.size()

#WIDTH=736
#HEIGHT=736


levels=4
level_update=1
startingspeed=10

game_complete=False
game_over=False

nohealty_food=["burguer","donuts", "fries", "pizza"]

level_list=[]

def add_food(level_update):
	global level_list
	level_list.append("salad")
	for x in range(level_update):
		random_food=random.choice(nohealty_food)
		level_list.append(random_food)
	i=0
	for random_food in level_list:
		food=Actor(random_food)
		level_list[i]=food
		i=i+1

	# place the items with right gap on screen - 800/+1 item u have == gap between
	x=len(level_list)
	gap=WIDTH/(x+1)
	index=1
	for food in level_list:
		xvalue=index*gap
		food.x=xvalue
		index=index+1

	#adding animation 
	for food in level_list:
		speed=startingspeed-level_update+1
		#print(speed)
		food.anchor=("center","bottom")
		food=animate(food,duration=speed,on_finished=gameoverfunc,y=HEIGHT)

def gameoverfunc():
	global game_over
	game_over=True
		
def on_mouse_down(pos):
	global game_complete, level_update, level_list
	for food in level_list:
		if food.collidepoint(pos):
			if food.image=="salad":
				if level_update==4:
					game_complete=True
				else:
					level_update=level_update+1
					level_list=[]
			else:
				gameoverfunc()


def draw():
	screen.blit("wallpaper.jpg",(0,0))
	
	if game_complete==True:
		screen.draw.text("YOU WON!", (0,0), fontsize=50, color="white")
	elif game_over==True:
		screen.draw.text("GAME OVER", (0,0), fontsize=50, color="white")
	else:
		for food in level_list:
			food.draw()



def update():
	if len(level_list) == 0:
		add_food(level_update)
		




pgzrun.go()