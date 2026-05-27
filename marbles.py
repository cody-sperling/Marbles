import tkinter as tk
import random
import time
import math
import sys


#tkinter canvas stuff
root = tk.Tk()
canvas = tk.Canvas(root,width=1000,height=500,bg="black")
canvas.pack()
root.title("Marbles")



def dec2hex(r,g,b):
    return f'#{r:02x}{g:02x}{b:02x}'

bg_check=0


class Marbles:
    def __init__(self,flag=0):
        self.color = [255,255,255]

        self.position = [random.randint(100,900),random.randint(100,300)]
        self.size = 15
        self.stuck = False
        self.xdirection = random.uniform(-.25,.25)
        self.ydirection = random.uniform(-.25,.25)
        if (self.xdirection == 0) and (flag == 0):
            self.xdirection = .25
        if (self.ydirection == 0 and (flag == 0)):
            self.ydirection = .25



        if flag == 1:
            self.position = [500,250]
            self.stuck = True
            self.xdirection = 0
            self.ydirection = 0
            self.color = [110,177,126]


    def move(self):

        if self.stuck == True:
            self.xdirection = 0
            self.ydirection = 0

        if (self.position[0] <= 0) or (self.position[0] >= 985):
            self.xdirection = -self.xdirection

        if (self.position[1] <= 0) or (self.position[1] >= 485):
            self.ydirection = -self.ydirection


        self.position[0] += self.xdirection
        self.position[1] += self.ydirection

        if (self.position[0] == 985 and self.position[1] == 0) or (self.position[0] == 985 and self.position[1] == 485) or (self.position[0] == 0 and self.position[1] == 0) or (self.position[0] == 0 and self.position[1] == 485):
            global bg_check
            if bg_check % 2 == 0:
                canvas.config(bg="white")
                print("Corner")
                bg_check+=1
            elif bg_check % 2 != 0:
                canvas.config(bg="black")
                print("Corner")
                bg_check+=1



    def draw(self):



        canvas.create_oval(self.position[0],self.position[1],self.position[0]+self.size,self.position[1]+self.size,fill=dec2hex(self.color[0],self.color[1],self.color[2]))


    def collision(self,ball):


        if (self.stuck and not ball.stuck) and (math.sqrt(((self.position[0]-ball.position[0])**2)+((self.position[1]-ball.position[1])**2)) <= self.size):
            ball.stuck = True

            if self.color[0] + 20 <= 255:
                ball.color[0] = self.color[0] + 20

            elif self.color[0] + 10 <= 255:
                ball.color[0] = self.color[0] + 10

            else:
                ball.color[0] = 255

            if self.color[1] - 20 >= 0:
                ball.color[1] = self.color[1] - 20

            elif self.color[1] - 10 >= 0:
                ball.color[1] = self.color[1] - 10

            else:
                ball.color[1] = 0

            ball.color[2] = self.color[2]



            if ball.color[0] == 255:
                if ball.color[2] - 10 >= 0:
                    ball.color[2] -= 10




        if (ball.stuck and not self.stuck) and (math.sqrt(((self.position[0]-ball.position[0])**2)+((self.position[1]-ball.position[1])**2)) <= self.size):
            self.stuck = True



            if ball.color[0] + 20 <= 255:
                self.color[0] = ball.color[0] + 20

            elif ball.color[0] + 10 <= 255:
                self.color[0] = ball.color[0] + 10
            else:
                self.color[0] = 255

            if ball.color[1] - 20 >= 0:
                self.color[1] = ball.color[1] - 20

            elif ball.color[1] - 10 >= 0:
                self.color[1] = ball.color[1] - 10

            else:
                self.color[1] = 0

            self.color[2] = ball.color[2]

            if self.color[0] == 255:
                if self.color[2] - 10 >= 0:
                    self.color[2] -= 10



if len(sys.argv) == 1:
    ball_count = int(input("Enter the number of balls you want: "))
elif len(sys.argv) == 2:
    ball_count = int(sys.argv[1])
else:
    sys.exit()

#first 10 balls
list_of_balls = []

for i in range(ball_count):
    b = Marbles()
    list_of_balls.append(b)


#first stuck marble
middle = Marbles(1)
list_of_balls.append(middle)




#main program
while True:
    counter = 0
    canvas.delete("all")
    for i in range(len(list_of_balls)):
        list_of_balls[i].move()
        list_of_balls[i].draw()
        for p in range(len(list_of_balls)):
            list_of_balls[i].collision(list_of_balls[p])


    canvas.update()



#working 
    for i in range(len(list_of_balls)):
        if list_of_balls[i].stuck:
            counter+=1
            if counter == len(list_of_balls):
                counter=0
                
        
                for i in range(10):
                    b = Marbles()
                    list_of_balls.append(b)
                    #for p in range(len(list_of_balls)):
                        #if (list_of_balls[i].position[0] == list_of_balls[p].position[0]) and (list_of_balls[i].position[1] == list_of_balls[p].position[1]):
                            #list_of_balls.pop(p)




root.mainloop()
