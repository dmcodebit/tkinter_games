import tkinter as tk
import random

root = tk.Tk()
root.title("Catch the Falling Object Game")
root.geometry("400x400")

score = 0
speed = 10  

canvas = tk.Canvas(root, width=400, height=400, bg="lightblue")
canvas.pack()

basket = canvas.create_rectangle(170, 350, 230, 370, fill="green")

objects = ['red', 'yellow', 'blue', 'green', 'purple']  
falling_object = None

def create_falling_object():
    global falling_object
    color = random.choice(objects)
    x_pos = random.randint(50, 350)
    falling_object = canvas.create_oval(x_pos-15, 0, x_pos+15, 30, fill=color)
    fall_object()

def fall_object():
    global score
    if falling_object:
        canvas.move(falling_object, 0, speed)  
        current_pos = canvas.coords(falling_object)
        
        if current_pos[3] >= 370:  
            if current_pos[0] > canvas.coords(basket)[0] and current_pos[2] < canvas.coords(basket)[2]:
                score += 1  
            else:
                score_label.config(text=f"Game Over! Final Score: {score}")
                return  
            canvas.delete(falling_object)  
            create_falling_object()  
            score_label.config(text=f"Score: {score}")
        else:
            root.after(50, fall_object)  

def move_basket(event):
    if event.keysym == "Left":
        canvas.move(basket, -30, 0)  
    elif event.keysym == "Right":
        canvas.move(basket, 30, 0)  

score_label = tk.Label(root, text=f"Score: {score}", font=("Helvetica", 16))
score_label.pack()

root.bind("<Left>", move_basket)
root.bind("<Right>", move_basket)

create_falling_object()

root.mainloop()