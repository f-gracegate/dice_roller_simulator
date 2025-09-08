import random
import tkinter as tk
from tkinter import font

class DiceRollSimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("Dice Roll Simulator")
        self.root.geometry("600x500")
        self.root.configure(bg="#2C3E50")
        
        # Initialize variables
        self.rolls = 0
        self.total = 0
        
        # Create custom fonts
        self.title_font = font.Font(family="Helvetica", size=24, weight="bold")
        self.dice_font = font.Font(family="Helvetica", size=18)
        self.button_font = font.Font(family="Helvetica", size=14, weight="bold")
        self.stats_font = font.Font(family="Helvetica", size=12)
        
        # Create UI elements
        self.create_widgets()
        
    def create_widgets(self):
        # Title
        title_label = tk.Label(
            self.root, 
            text="Dice Roll Simulator", 
            font=self.title_font,
            fg="#ECF0F1",
            bg="#2C3E50"
        )
        title_label.pack(pady=20)
        
        # Instructions
        instructions = tk.Label(
            self.root,
            text="Click 'Roll Dice' to roll or press the SPACE key",
            font=self.stats_font,
            fg="#BDC3C7",
            bg="#2C3E50"
        )
        instructions.pack(pady=5)
        
        # Dice frame
        dice_frame = tk.Frame(self.root, bg="#2C3E50")
        dice_frame.pack(pady=30)
        
        # Dice labels
        self.dice1_label = tk.Label(
            dice_frame,
            text="⚁",
            font=font.Font(size=60),
            fg="#ECF0F1",
            bg="#2C3E50"
        )
        self.dice1_label.pack(side=tk.LEFT, padx=20)
        
        self.dice2_label = tk.Label(
            dice_frame,
            text="⚂",
            font=font.Font(size=60),
            fg="#ECF0F1",
            bg="#2C3E50"
        )
        self.dice2_label.pack(side=tk.LEFT, padx=20)
        
        # Result label
        self.result_label = tk.Label(
            self.root,
            text="Ready to roll!",
            font=self.dice_font,
            fg="#ECF0F1",
            bg="#2C3E50"
        )
        self.result_label.pack(pady=20)
        
        # Roll button
        self.roll_button = tk.Button(
            self.root,
            text="Roll Dice",
            font=self.button_font,
            bg="#3498DB",
            fg="white",
            activebackground="#2980B9",
            activeforeground="white",
            relief=tk.FLAT,
            padx=20,
            pady=10,
            command=self.roll_dice
        )
        self.roll_button.pack(pady=20)
        
        # Stats frame
        stats_frame = tk.Frame(self.root, bg="#34495E", relief=tk.RAISED, bd=1)
        stats_frame.pack(pady=20, ipadx=10, ipady=10)
        
        # Stats labels
        self.rolls_label = tk.Label(
            stats_frame,
            text="Rolls: 0",
            font=self.stats_font,
            fg="#ECF0F1",
            bg="#34495E"
        )
        self.rolls_label.pack()
        
        self.average_label = tk.Label(
            stats_frame,
            text="Average: 0.00",
            font=self.stats_font,
            fg="#ECF0F1",
            bg="#34495E"
        )
        self.average_label.pack()
        
        # Bind keyboard events
        self.root.bind("<space>", lambda event: self.roll_dice())
        self.root.focus_set()  # Set focus to receive key events
        
    def get_dice_face(self, value):
        # Unicode dice faces
        dice_faces = ["⚀", "⚁", "⚂", "⚃", "⚄", "⚅"]
        return dice_faces[value - 1]
    
    def roll_dice(self):
        # Roll two dice
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        total_roll = dice1 + dice2
        
        # Update dice display
        self.dice1_label.config(text=self.get_dice_face(dice1))
        self.dice2_label.config(text=self.get_dice_face(dice2))
        
        # Update result
        self.result_label.config(text=f"You rolled: {dice1} and {dice2} = {total_roll}")
        
        # Update stats
        self.rolls += 1
        self.total += total_roll
        average = self.total / self.rolls
        
        self.rolls_label.config(text=f"Rolls: {self.rolls}")
        self.average_label.config(text=f"Average: {average:.2f}")
        
        # Animate the button press
        self.animate_button()
    
    def animate_button(self):
        # Simple animation for button press
        original_bg = self.roll_button.cget("bg")
        self.roll_button.config(bg="#2980B9")
        self.root.after(100, lambda: self.roll_button.config(bg=original_bg))

if __name__ == "__main__":
    root = tk.Tk()
    app = DiceRollSimulator(root)
    root.mainloop()