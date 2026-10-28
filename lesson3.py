# 2) მომხმარებელს შემოაყვანინე სამი რიცხვი, ხოლო პროგრამამ დაბეჭდოს მათი საშუალო არითმეტიკული.

# 3) მომხმარებელს შემოატანინე ორი რიცხვი და დაბეჭდე მათი ჯამი.

# 4) input ფუნქციის საშუალებით შემოიყვანეთ თქვენი და თქვენი ოჯახის წევრების სახელები და დაპრინტეთ ერთი დიდი წინადადება კონკატენაციის სახით.

# 5) მომხმარებელს შემოატანინეთ მისი ქალაქის, უბნის, კორპუსის და სართულის შესახებ ინფორმაცია (რომლებიც უნდა შეინახოთ ცალ-ცალკე ცვლადებში). მაგ. city = "Tbilisi", District = "{თქვენი უბანი}" და ა.შ. საბოლოოდ print() ბრძანების საშუალებით ტერმინალში გამოიტანეთ მომხმარებლის სრული მისამართი.

# 6) მომხმარებელს შემოატანინეთ ასაკი და ამოყენებითმსგავსი ფორმატის წინადადება: 
# "You are ასაკი years old".


# დავალება 2
num1 = int(input("enter your first number: "))
num2 = int(input("enter your second number: "))
num3 = int(input("enter your third number: "))
print((num1 + num2 + num3)/ 3)


#დავალება 3
a = int(input("enter your first number: "))
b = int(input("enter your second number: "))
print(a + b)
#დავალება 4
ab = input("enter your mothers name here: ")
bc = input("enter your fathers name here: ")
ac = input("enter your name here: ")
cb = input("enter your grandmothers name here: ")
print("my name is " + ac + "," +" my fathers name is " + bc + "," + " my mothers name is " + ab + "," + " my grandmothers name is " + cb + ".")








#დავალება 5
city = input("enter your city here: ")
district = input("enter your district here: ")
building = input("enter your building here: ")
floor = input("enter your floor here: ")
print(city + " " + district + " " + building + " " + floor )
#დავალება 6
age = input("enter your age here: ")
A = "you"
B = "are"
C = "years"
D = "old"
print("you" + " " + "are" + " " + age + " " + "years" + " " + "old" )

