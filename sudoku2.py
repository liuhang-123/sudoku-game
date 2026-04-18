import numpy as np
import random
import pygame
NUMBER_OF_EMPTY_BOX=30
points=[]
for x in [0,1,2]:
	for y in [0,1,2]:
		for z in [0,1,2]:
			for a in [0,1,2]:
				points.append([x,y,z,a])
points_cop=points[:]
print(points)

def compare_(x,y):
	x=x
	y=y
	if x[0]==y[0] and x[1]==y[1]:
		return True
	elif x[0]==y[0] and x[2]==y[2]:
		return True
	elif x[1]==y[1] and x[3]==y[3]:
		return True
	else:
		return False

trying=True
while trying:
	map_=np.zeros(81,dtype=int)
	map_.shape=(3,3,3,3)



	for point in points:
		numli=[ np.int64(1), np.int64(2), np.int64(3), np.int64(4), np.int64(5),np.int64(6), np.int64(7), np.int64(8), np.int64(9)]
		random.shuffle(numli)
	
		unlegallist=[]
		for x in points:
			if compare_(point,x):
				unlegallist.append(map_[x[0]][x[1]][x[2]][x[3]])
		unlegallist=list(set(unlegallist))

	

		for x in numli:
			if x not in unlegallist:
			
				map_[point[0]][point[1]][point[2]][point[3]]=x
				break
	trying=False
	for x in map_:
		for y in x:
			 for z in y:
			 	 for a in z:
			 	 	if a==0:
			 	 		trying=True

map_cop=map_.copy()
print(map_)
for x in list(range(NUMBER_OF_EMPTY_BOX)):
	y=random.choice(points_cop)
	points_cop.remove(y)
	map_[y[0]][y[1]][y[2]][y[3]]=0
map_cop2=map_.copy()


#key map for user input
key_mapping={}
for i in range(1,10):
    key_mapping[getattr(pygame, f'K_{i}')] = i


def pri_screen(tex,loc,color):
	tex=tex
	loc=loc
	color=color
	text=font.render(tex,True,color)
	screen.blit(text,loc)
running=True
def check_ev(running=running):
	for event in pygame.event.get():
		if event.type == pygame.QUIT:

			running = False	
		if event.type == pygame.MOUSEBUTTONDOWN:
			mouse_pos = pygame.mouse.get_pos()
			for rec in recli:

				if mouse_pos[0] in range(rec[0][0],rec[0][0]+40) and mouse_pos[1] in range(rec[0][1],rec[0][1]+40) and map_cop2[rec[1][0]][rec[1][1]][rec[1][2]][rec[1][3]] ==0:

					if event.button==1:
						

						drawmap()

						
						global chosen_box
						chosen_box=rec
						for x in points:
							if compare_(x,chosen_box[1]):
								pygame.draw.rect(screen,[90,200,90],[(x[1]+1)*150+(x[3]+1)*45,(x[0]+1)*150+(x[2]+1)*45,40,40],2)

						pygame.draw.rect(screen,[90,200,90],[rec[0][0],rec[0][1],40,40],4)
						pygame.display.flip()
		elif event.type == pygame.KEYDOWN:
			if event.key in key_mapping and 'chosen_box' in globals():
				tex = key_mapping[event.key]

				#drawmap()
				pygame.draw.rect(screen,[255,250,240],[chosen_box[0][0],chosen_box[0][1],40,40],0)
				
				pri_screen(str(tex),(chosen_box[0][0]+13,chosen_box[0][1]+13),[105,105,105])
				wrong=False
				for x in points:
					if compare_(x,chosen_box[1]) and map_[x[0]][x[1]][x[2]][x[3]]==tex and x!=chosen_box[1]:
						pygame.draw.rect(screen,[239,9,19],[chosen_box[0][0],chosen_box[0][1],40,40],4)
						
						pygame.draw.rect(screen,[239,9,19],[(x[1]+1)*150+(x[3]+1)*45,(x[0]+1)*150+(x[2]+1)*45,40,40],3)
						wrong=True
				if wrong==False:
					map_[chosen_box[1][0]][chosen_box[1][1]][chosen_box[1][2]][chosen_box[1][3]]=tex
					pygame.draw.rect(screen,[139,69,19],[chosen_box[0][0],chosen_box[0][1],40,40],2)
					del globals()['chosen_box']
				pygame.display.flip()

			
	return running

def drawmap(map=map_):
	screen.fill([255,250,240])
	for x in recli:

		color=[244,164,96]
		
		
			
		if map_[x[1][0]][x[1][1]][x[1][2]][x[1][3]]==0:
			color=[255,250,240]
		elif map_cop2[x[1][0]][x[1][1]][x[1][2]][x[1][3]]==0:
			color=[105,105,105]
			
		pri_screen(str(map_[x[1][0]][x[1][1]][x[1][2]][x[1][3]]),(x[0][0]+13,x[0][1]+13),color)
		pygame.draw.rect(screen,[139,69,19],[x[0][0],x[0][1],40,40],2)

	


	
recli=[]

Roll_n=0
for Roll in map_:
	Roll_n+=1
	Col_n=0
	for Col in Roll:
		Col_n+=1
		roll_n=0
		for roll in Col:
			roll_n+=1
			col_n=0
			for col in roll:
				col_n+=1
				recli.append([[Col_n*150+col_n*45,Roll_n*150+roll_n*45],[Roll_n-1,Col_n-1,roll_n-1,col_n-1]])


	


pygame.init()


screen = pygame.display.set_mode((800,800))

font =  pygame.font.Font(None, 30)
screen.fill([255,250,240])
drawmap()
pygame.display.flip()
while check_ev():

	pass





	
	
