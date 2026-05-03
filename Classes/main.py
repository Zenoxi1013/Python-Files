from tkinter import *
import random

WIDTH = 900
HEIGHT = 560
FLOOR_Y = HEIGHT - 110

root = Tk()
root.title("Geometry Dash Lite")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.resizable(False, False)
root.config(bg="#0a0f1e")

canvas = Canvas(root, width=WIDTH, height=HEIGHT, bg="#090b19", highlightthickness=0)
canvas.pack()

title_label = Label(root, text="Geometry Dash Lite", fg="#72f0ff", bg="#090b19", font=("Segoe UI", 22, "bold"))
title_label.place(x=14, y=10)

score_label = Label(root, text="SCORE: 0", fg="#ffffff", bg="#090b19", font=("Segoe UI", 12, "bold"))
score_label.place(x=14, y=52)

hint_label = Label(root, text="Press SPACE to jump — Press R to restart", fg="#b0c8ff", bg="#090b19", font=("Segoe UI", 10))
hint_label.place(x=14, y=80)

message_label = Label(root, text="", fg="#ff5b5b", bg="#090b19", font=("Segoe UI", 18, "bold"))
message_label.place(x=WIDTH // 2 - 160, y=HEIGHT // 2 - 20)

stars = [(random.randint(10, WIDTH - 10), random.randint(10, FLOOR_Y - 40), random.randint(1, 3)) for _ in range(80)]

def draw_background():
    canvas.delete("bg")
    canvas.create_rectangle(0, 0, WIDTH, FLOOR_Y + 10, fill="#090b19", outline="", tags="bg")
    for x, y, size in stars:
        canvas.create_oval(x, y, x + size, y + size, fill="#88d7ff", outline="", tags="bg")
    canvas.create_rectangle(0, FLOOR_Y, WIDTH, HEIGHT, fill="#121830", outline="", tags="bg")
    for i in range(12):
        x = i * 80
        canvas.create_line(x, FLOOR_Y, x + 40, FLOOR_Y, fill="#32496d", width=8, tags="bg")

class GeometryDash:
    def __init__(self):
        self.reset()
        root.bind("<space>", self.jump)
        root.bind("<KeyPress-r>", self.restart)
        self.update()

    def reset(self):
        self.player_x = 120
        self.player_y = FLOOR_Y - 48
        self.player_size = 42
        self.velocity = 0
        self.gravity = 1.0
        self.jump_force = -17
        self.on_ground = True
        self.obstacles = []
        self.ticks = 0
        self.score = 0
        self.spawn_rate = 90
        self.speed = 10
        self.game_over = False
        self.message_text = ""
        score_label.config(text="SCORE: 0")
        message_label.config(text="")

    def jump(self, event=None):
        if not self.game_over and self.on_ground:
            self.velocity = self.jump_force
            self.on_ground = False

    def restart(self, event=None):
        if self.game_over:
            self.reset()

    def spawn_obstacle(self):
        width = random.choice([32, 42, 52])
        height = random.choice([48, 72, 96])
        x = WIDTH + 20
        y = FLOOR_Y - height
        self.obstacles.append({"x": x, "w": width, "h": height})

    def update(self):
        if not self.game_over:
            self.ticks += 1
            self.velocity += self.gravity
            self.player_y += self.velocity
            if self.player_y >= FLOOR_Y - self.player_size:
                self.player_y = FLOOR_Y - self.player_size
                self.velocity = 0
                self.on_ground = True

            if self.ticks % self.spawn_rate == 0:
                self.spawn_obstacle()
                if self.spawn_rate > 50:
                    self.spawn_rate -= 1

            for obstacle in self.obstacles:
                obstacle["x"] -= self.speed

            self.obstacles = [obs for obs in self.obstacles if obs["x"] + obs["w"] > -20]

            self.score = self.ticks // 5
            score_label.config(text=f"SCORE: {self.score}")

            if self.check_collisions():
                self.game_over = True
                self.message_text = "GAME OVER — Press R to restart"
                message_label.config(text=self.message_text)

        self.draw()
        root.after(20, self.update)

    def check_collisions(self):
        player_left = self.player_x
        player_top = self.player_y
        player_right = self.player_x + self.player_size
        player_bottom = self.player_y + self.player_size

        for obstacle in self.obstacles:
            obs_left = obstacle["x"]
            obs_top = FLOOR_Y - obstacle["h"]
            obs_right = obstacle["x"] + obstacle["w"]
            obs_bottom = FLOOR_Y
            if (player_right > obs_left and player_left < obs_right and player_bottom > obs_top):
                return True
        return False

    def draw(self):
        canvas.delete("game")
        draw_background()

        for obstacle in self.obstacles:
            x = obstacle["x"]
            y = FLOOR_Y - obstacle["h"]
            canvas.create_rectangle(x, y, x + obstacle["w"], FLOOR_Y, fill="#ff4e57", outline="#ff9a8a", width=2, tags="game")

        glow = canvas.create_oval(
            self.player_x - 12,
            self.player_y - 10,
            self.player_x + self.player_size + 12,
            self.player_y + self.player_size + 10,
            fill="",
            outline="#72f0ff",
            width=2,
            tags="game",
        )
        canvas.create_rectangle(
            self.player_x,
            self.player_y,
            self.player_x + self.player_size,
            self.player_y + self.player_size,
            fill="#56d0ff",
            outline="#e2ffff",
            width=3,
            tags="game",
        )

        if self.game_over:
            canvas.create_text(
                WIDTH // 2,
                HEIGHT // 2 + 40,
                text="Press R to try again",
                fill="#f4f4f4",
                font=("Segoe UI", 14, "bold"),
                tags="game",
            )

DashGame = GeometryDash()
root.mainloop()