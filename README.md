Below are the original project instructions:

Introduction

You will make a program will several bouncing marbles. The marbles will form a tree-like structure as they become "stuck" to one another.


Note: If you use LLMs for generating or debugging all or any part of your code, please provide an additional file with your prompts.

Requirements

Use a graphics library (like Tkinter) that allows you to print simple, primitive shapes to the screen. You will have to work locally (not on the server) in order to use Tkinter. You should have a “main loop” in which the screen refreshes each time and marbles are all moved by a little bit on each iteration. The marbles must have their own attributes that make sense according to object-oriented design.


[On a monitor, (x,y) goes across and then down. The top left corner is (0,0).]

To start, begin with a single "stuck" marble.
 
Generate several dozens of other marbles that are not "stuck." These Marbles have non-zero velocity.
If the edge of a marble hits the edge of the screen, it should reverse velocities so as to stay within the bounds of the screen.

Marbles that become "stuck" take on the color of the Marble they collided with and are given a slight color shift.

Once all marbles become "stuck", generate 10 or so new marbles.

Guideline

Design little by little! Test your program after every new line of code.
First, have Python open a canvas window that is blank.
Second, create necessary classes and objects.
Third, make a main loop where each iteration changes the x and y position of the objects by some amount. Delete the canvas, draw, update canvas, sleep, repeat.
Fourth, have the marbles bounce off the sides of the screen correctly (as described above).
One marble should begin "stuck." Any moving marble that touches the "stuck" marble also becomes stuck and absorbs the color of the marble it hit. Offset the color of the newly stuck marble by some amount (for example, make it slightly more red or slightly more blue) so over time the color of the stuck marbles will become more intense.
The stuck marbles will form a tree-like structure and continue to build to it.

The following function can help you add RGB to Tkinter.

def dec2hex(r,g,b):
    return f'#{r:02x}{g:02x}{b:02x}'

canvas.create_oval([50,50,100,100],fill=dec2hex(123,48,255), width=0)
