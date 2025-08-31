import tkinter as tk
import random

# Constants
WINDOW_WIDTH = 900
WINDOW_HEIGHT = 900
GRAVITY = 3
JUMP_STRENGTH = -40  
PIPE_SPEED = 70
PIPE_GAP = 500   
PIPE_WIDTH = 70

class FlappyBird:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Flappy Bird")
        self.window.resizable(False, False)

        # Canvas
        self.canvas = tk.Canvas(self.window, width=WINDOW_WIDTH, height=WINDOW_HEIGHT, bg="skyblue")
        self.canvas.pack()

        # Load bird image (resized directly in tkinter)
        self.bird_img = tk.PhotoImage(file="bird.png")
        self.bird_img = self.bird_img.subsample(17,17)  # Reduce size
        self.bird = self.canvas.create_image(10, 200, image=self.bird_img, anchor=tk.CENTER) 
        self.bird_velocity = 0

        # Pipes
        self.pipes = []
        self.create_pipe()

        # Score
        self.score = 0
        self.score_text = self.canvas.create_text(200, 50, text="Score: 0", font=("Arial", 16), fill="white")

        # Key bindings
        self.window.bind("<space>", self.jump)

        # Game loop
        self.update_game()
        self.window.mainloop()

    def jump(self, event):
        self.bird_velocity = JUMP_STRENGTH

    def create_pipe(self):
        pipe_height = random.randint(100, 300)
        top_pipe = self.canvas.create_rectangle(WINDOW_WIDTH, 0, WINDOW_WIDTH + PIPE_WIDTH, pipe_height, fill="green")
        bottom_pipe = self.canvas.create_rectangle(WINDOW_WIDTH, pipe_height + PIPE_GAP, 
                                                   WINDOW_WIDTH + PIPE_WIDTH, WINDOW_HEIGHT, fill="green")
        self.pipes.append((top_pipe, bottom_pipe))

    def update_game(self):
        # Move bird
        self.bird_velocity += GRAVITY
        self.canvas.move(self.bird, 0, self.bird_velocity)

        # Get bird position
        bird_coords = self.canvas.bbox(self.bird)
        if not bird_coords:
            return
        bird_x1, bird_y1, bird_x2, bird_y2 = bird_coords

        # Check collision with ground
        if bird_y2 >= WINDOW_HEIGHT:
            self.game_over()
            return

        # Move pipes
        for pipe in self.pipes:
            self.canvas.move(pipe[0], -PIPE_SPEED, 0)
            self.canvas.move(pipe[1], -PIPE_SPEED, 0)

        # Check if pipes are out of the screen and remove them
        if self.canvas.coords(self.pipes[0][0])[2] < 0:
            self.canvas.delete(self.pipes[0][0])
            self.canvas.delete(self.pipes[0][1])
            self.pipes.pop(0)
            self.create_pipe()
            self.score += 1
            self.canvas.itemconfig(self.score_text, text=f"Score: {self.score}")

        # Check collision with pipes
        for pipe in self.pipes:
            if self.check_collision(bird_coords, self.canvas.coords(pipe[0])) or \
               self.check_collision(bird_coords, self.canvas.coords(pipe[1])):
                self.game_over()
                return

        self.window.after(30, self.update_game)

    def check_collision(self, bird, pipe):
        bx1, by1, bx2, by2 = bird
        px1, py1, px2, py2 = pipe
        return bx1 < px2 and bx2 > px1 and by1 < py2 and by2 > py1

    def game_over(self):
        self.canvas.create_text(WINDOW_WIDTH//2, WINDOW_HEIGHT//2, text="Game Over!", font=("Arial", 100), fill="red")
        self.window.unbind("<space>")

if __name__ == "__main__":
    FlappyBird()