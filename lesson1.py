from turtle import*


#we want to paint a house

#step one draw a square
width(7)
speed(5)
color("grey")
forward(200)
left(90)

forward(200)
left(90)

forward(200)
left(90)

forward(200)
left(90)
#end of square

#drawing a door
begin_fill()
forward(70)
color("yellow")
left(90)
forward(120)     #height of the door
right(90)
forward(60)
right(90)
forward(120)
end_fill()

penup()
goto(200,200)
pendown()

color("red")
right(150)
begin_fill()
forward(200)
left(120)
forward(200)
end_fill()
#drawing windows

begin_fill()
penup()
goto(20,180)
pendown()

color("blue")
left(30)


forward(30)
left(90)
forward(30)
left(90)
forward(30)
left(90)
forward(30)
end_fill()

begin_fill()
penup()
goto(180,180)
pendown()

forward(30)
left(90)
forward(30)
left(90)
forward(30)
left(90)
forward(30)
end_fill()





exitonclick()