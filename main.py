from turtle import *

from time import sleep

t=Turtle()

t.speed(100)

t.hideturtle()


def desenhar_retangulo(x, y, larg, alt, color):
    t.pu()
    t.goto(x, y)
    t.pd()

    t.begin_fill()
    t.fillcolor(color)
    for _ in range(2):
        t.forward(larg)
        t.left(90)
        t.forward(alt)
        t.left(90)
    t.end_fill()

#JAPAO


def circulo_vermelho_japao(x, y, tamanho, color):
    t.pu()
    t.goto(x, y)
    t.pd()
    t.color(color)
    t.begin_fill()
    t.circle(tamanho)
    t.end_fill()

    

def bandeira_japao():
    desenhar_retangulo(-100, -50, 200, 130, "white")
    circulo_vermelho_japao(0, -25, 40, "red")

bandeira_japao()  

sleep(2)
t.clear()

#ITALIA

def bandeira_italia():
    desenhar_retangulo(-200, -200, 50, 150, "green")
    desenhar_retangulo(-150, -200, 50, 150, "white")
    desenhar_retangulo(-100, -200, 50, 150, "red")

bandeira_italia()

sleep(2)
t.clear()

#IEMEN DO SUL

def desenhar_triangulo_iemen(x, y, color):
    t.pu()
    t.goto(x, y)
    t.pd()
    t.color(color)
    t.begin_fill()
    t.goto(-50, 0)
    t.goto(-150, 100)
    t.goto(-150, -100)
    t.end_fill()

def estrela_vermelha_iemen(x, y, larg, alt, color):
    t.pu()
    t.goto(x, y)
    t.pd()
    t.color(color)
    t.right(larg)
    t.begin_fill()

    for _ in range(5):
        t.fd(alt)
        t.right(144)
    
    t.end_fill()


def bandeira_iemen():
    desenhar_retangulo(-150, 33, 300, 67, "red")
    desenhar_retangulo(-150, -34, 300, 67, "white")
    desenhar_retangulo(-150, -100, 300, 67, "black")
    desenhar_triangulo_iemen(-150, -100, "skyblue")
    estrela_vermelha_iemen(-125, 20, 20, 45, "red")
    
bandeira_iemen()

sleep(2)
t.clear()








































mainloop()


