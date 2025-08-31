import tkinter as tk
import random

root = tk.Tk()
root.title('Ping Pong Game')
root.geometry('400x400')

canvas = tk.Canvas(root, width=400, height=400, bg='black')
canvas.pack()

paddle = canvas.create_rectangle(150,370,250,380,fill='white')

ball = canvas.create_oval(190,190,210,210, fill= 'red')
ball_dx, ball_dy = 4 , -4

score = 0
score_label = tk.Label(root, text=f'Score:{score}', font = ('Helvetica', 14), bg='black', fg='white')
score_label.pack()


def move_paddle(event):
    if event.keysym == 'Left':
        canvas.move(paddle, -20,0)
    elif event.keysym == 'Right':
        canvas.move(paddle, 20, 0)


def move_ball():
    global ball_dx, ball_dy, score
    canvas.move(ball, ball_dx, ball_dy)
    bx1,by1,bx2,by2 = canvas.coords(ball)
    px1, _, px2, _ = canvas.coords(paddle)
    if bx1 <= 0 or bx2>= 400:
        ball_dx = -ball_dx
    if by1 <= 0:
        ball_dy = -ball_dy
    if  by2 >= 370 and px1 < bx2 and px2 > bx1:
        ball_dy = -ball_dy
        score += 1
        score_label.config(text=f"Score: {score}")
    if by2 > 400:
        score_label.config(text='Game Over!!! Press R to Restart')
        return 
    root.after(30, move_ball)

def restart_game(event):
    global score, ball_dx, ball_dy
    score = 0
    score_label.config(text=f'Score: {score}')
    canvas.coords(ball, 190,190,210,210)
    ball_dx, ball_dy = 10,-10
    move_ball() 

root.bind('<Left>', move_paddle)   
root.bind('<Right>', move_paddle) 
root.bind('r', restart_game) 

move_ball()
root.mainloop()