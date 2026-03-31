import tkinter as tk
import random
import time

# -------- SETTINGS --------
TIME_LIMIT = 60

# Create pairs of symbols and shuffle
symbols = ['🍎','🍌','🍇','🍉','🍒','🍍','🥝','🍑'] * 2
random.shuffle(symbols)


class MemoryGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Memory Game")

        # Game variables
        self.buttons = []
        self.first = None
        self.second = None
        self.matches = 0
        self.start_time = time.time()

        # Timer label
        self.timer = tk.Label(root, text="Time: 60", font=("Arial", 14))
        self.timer.grid(row=4, column=0, columnspan=4)

        self.create_buttons()
        self.update_timer()

    # -------- CREATE BUTTONS --------
    def create_buttons(self):
        for i in range(16):
            btn = tk.Button(self.root, text="?", width=8, height=4,
                            command=lambda i=i: self.click(i))
            btn.grid(row=i // 4, column=i % 4)
            self.buttons.append(btn)

    # -------- WHEN USER CLICKS --------
    def click(self, i):
        # Ignore if already opened
        if self.buttons[i]["text"] != "?":
            return

        # Show symbol
        self.buttons[i]["text"] = symbols[i]

        # First card
        if self.first is None:
            self.first = i
        else:
            self.second = i
            self.root.after(500, self.check)

    # -------- CHECK MATCH --------
    def check(self):
        if symbols[self.first] == symbols[self.second]:
            self.matches += 1
        else:
            # Hide cards again
            self.buttons[self.first]["text"] = "?"
            self.buttons[self.second]["text"] = "?"

        # Reset
        self.first = None
        self.second = None

        # Win condition
        if self.matches == 8:
            self.end_game("🎉 You Win!")

    # -------- TIMER --------
    def update_timer(self):
        time_passed = int(time.time() - self.start_time)
        time_left = TIME_LIMIT - time_passed

        if time_left <= 0:
            self.timer.config(text="Time's Up!")
            self.end_game("⏰ Game Over")
        else:
            self.timer.config(text=f"Time: {time_left}")
            self.root.after(1000, self.update_timer)

    # -------- END GAME --------
    def end_game(self, message):
        for btn in self.buttons:
            btn.config(state="disabled")

        result = tk.Label(self.root, text=message, font=("Arial", 16))
        result.grid(row=5, column=0, columnspan=4)


# -------- RUN --------
root = tk.Tk()
game = MemoryGame(root)
root.mainloop()