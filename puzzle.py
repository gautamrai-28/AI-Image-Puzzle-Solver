import tkinter as tk
from tkinter import filedialog
import random
import time
import heapq
from PIL import Image, ImageTk

SIZE = 3
TILE_SIZE = 140
ANIMATION_SPEED = 0.015  
STEPS = 10               


BG_COLOR = "#0a0f1c"       
PANEL_COLOR = "#121b2e"    
TEXT_COLOR = "#e94560"
TILE_COLORS = ["#ff4757", "#ffa502", "#2ed573", "#1e90ff", 
               "#3742fa", "#ff7f50", "#2f3542", "#5352ed"]

class AnimatedButton(tk.Frame):
    """Custom button class to bypass macOS button limits and add hover/click animations."""
    def __init__(self, parent, text, command, highlight_color, width=14):
        super().__init__(parent, bg=highlight_color, bd=0)
        self.command = command
        self.color = highlight_color
        
        # The inner label leaves a 2px gap to create a "glowing border"
        self.label = tk.Label(self, text=text, font=("Segoe UI", 12, "bold"),
                              bg="#121b2e", fg=highlight_color, cursor="hand2",
                              width=width, pady=8)
        self.label.pack(padx=2, pady=2)
        
        # Bind interactive events
        self.label.bind("<Enter>", self.on_hover)
        self.label.bind("<Leave>", self.on_leave)
        self.label.bind("<Button-1>", self.on_click)
        self.label.bind("<ButtonRelease-1>", self.on_release)

    def on_hover(self, event):
        # Invert colors on hover
        self.label.config(bg=self.color, fg="#121b2e")

    def on_leave(self, event):
        # Revert colors when mouse leaves
        self.label.config(bg="#121b2e", fg=self.color)

    def on_click(self, event):
        # Flash white when clicked
        self.label.config(bg="white", fg="black")

    def on_release(self, event):
        # Trigger the action and return to hover state
        self.label.config(bg=self.color, fg="#121b2e")
        self.command()


class Puzzle:
    def __init__(self, root, mode):
        self.root = root
        self.mode = mode
        self.tiles = list(range(1, 9)) + [0]
        self.moves = 0
        self.start_time = time.time()
        self.game_over = False
        self.is_animating = False 
        self.confetti = []
        self.images = []
        self.canvas_items = {} 

        self.root.configure(bg=BG_COLOR)

        # Top Information Panel
        self.info_frame = tk.Frame(root, bg=BG_COLOR)
        self.info_frame.pack(pady=15)
        self.info = tk.Label(self.info_frame, text="Moves: 0  |  Time: 0s",
                             font=("Segoe UI", 16, "bold"), bg=BG_COLOR, fg="#00f0ff")
        self.info.pack()

        # Game Board Border
        self.frame = tk.Frame(root, bg="#334155", bd=2)
        self.frame.pack(pady=5)

        self.canvas = tk.Canvas(self.frame,
                                width=SIZE*TILE_SIZE,
                                height=SIZE*TILE_SIZE,
                                bg=PANEL_COLOR,
                                highlightthickness=0)
        self.canvas.pack(padx=3, pady=3)

        # --- NEW CONTROL DECK ---
        self.btn_frame = tk.Frame(root, bg=BG_COLOR)
        self.btn_frame.pack(pady=20)

        # Row 1 (Core Actions)
        AnimatedButton(self.btn_frame, "🔀 SHUFFLE", self.shuffle, "#00f0ff").grid(row=0, column=0, padx=10, pady=8)
        AnimatedButton(self.btn_frame, "🧠 AI SOLVE", self.solve, "#ff007f").grid(row=0, column=1, padx=10, pady=8)
        
        # Row 2 (Modes)
        AnimatedButton(self.btn_frame, "🔢 NUMBER", self.set_number, "#2ed573").grid(row=1, column=0, padx=10, pady=8)
        AnimatedButton(self.btn_frame, "🖼️ IMAGE", self.set_image, "#ffa502").grid(row=1, column=1, padx=10, pady=8)
        
        # Row 3 (Upload centered)
        AnimatedButton(self.btn_frame, "📂 UPLOAD CUSTOM", self.select_image, "#ffffff", width=31).grid(row=2, column=0, columnspan=2, pady=8)

        self.canvas.bind("<Button-1>", self.click)
        self.shuffle()
        self.update_timer()

    def is_solvable(self, state):
        inv_count = 0
        arr = [t for t in state if t != 0]
        for i in range(len(arr)):
            for j in range(i + 1, len(arr)):
                if arr[i] > arr[j]:
                    inv_count += 1
        return inv_count % 2 == 0

    def shuffle(self):
        if self.is_animating: return
        self.canvas.delete("all")
        
        while True:
            random.shuffle(self.tiles)
            if self.is_solvable(self.tiles) and self.tiles != list(range(1, 9)) + [0]:
                break
                
        self.moves = 0
        self.start_time = time.time()
        self.game_over = False
        self.confetti = []
        self.draw()

    def draw(self):
        self.canvas.delete("all")
        self.canvas_items.clear()

        for i in range(9):
            val = self.tiles[i]
            x = (i % 3) * TILE_SIZE
            y = (i // 3) * TILE_SIZE

            if val != 0:
                if self.mode == "image" and self.images:
                    item = self.canvas.create_image(x, y, anchor='nw', image=self.images[val-1])
                    self.canvas_items[val] = [item]
                else:
                    rect = self.canvas.create_rectangle(x+2, y+2, x+TILE_SIZE-2, y+TILE_SIZE-2,
                                                 fill=TILE_COLORS[val-1], outline="", tags=f"tile_{val}")
                    text = self.canvas.create_text(x+TILE_SIZE/2, y+TILE_SIZE/2, text=str(val),
                                            font=("Segoe UI", 36, "bold"), fill="white", tags=f"text_{val}")
                    self.canvas_items[val] = [rect, text]

        self.update_info()

    def update_info(self):
        if not self.game_over:
            elapsed = int(time.time() - self.start_time)
            self.info.config(text=f"Moves: {self.moves}  |  Time: {elapsed}s")

    def click(self, event):
        if self.game_over or self.is_animating: return

        col = event.x // TILE_SIZE
        row = event.y // TILE_SIZE
        index = row * 3 + col
        zero = self.tiles.index(0)

        if index in self.get_neighbors(zero):
            self.swap(index, zero)
            self.draw() 
            self.moves += 1
            self.check_win()

    def swap(self, i, j):
        self.tiles[i], self.tiles[j] = self.tiles[j], self.tiles[i]

    def get_neighbors(self, i):
        n = []
        r, c = i // 3, i % 3
        if r > 0: n.append(i - 3)
        if r < 2: n.append(i + 3)
        if c > 0: n.append(i - 1)
        if c < 2: n.append(i + 1)
        return n

    def animate_slide(self, val, from_idx, to_idx):
        fx, fy = (from_idx % 3) * TILE_SIZE, (from_idx // 3) * TILE_SIZE
        tx, ty = (to_idx % 3) * TILE_SIZE, (to_idx // 3) * TILE_SIZE
        
        dx = (tx - fx) / STEPS
        dy = (ty - fy) / STEPS
        
        items = self.canvas_items.get(val, [])
        for _ in range(STEPS):
            for item in items:
                self.canvas.move(item, dx, dy)
            self.root.update()
            time.sleep(ANIMATION_SPEED)

    def solve(self):
        if self.game_over or self.is_animating: return
        self.is_animating = True
        self.info.config(text="🤖 AI is computing optimal path...", fg="#ff007f")
        self.root.update()

        def h(state):
            return sum(abs((v-1)//3 - i//3) + abs((v-1)%3 - i%3)
                       for i, v in enumerate(state) if v != 0)

        start = tuple(self.tiles)
        goal = tuple(range(1, 9)) + (0,)
        pq = [(0, start, [])]
        visited = set()

        while pq:
            cost, state, path = heapq.heappop(pq)
            if state in visited: continue
            visited.add(state)

            if state == goal:
                self.animate_solution(path)
                return

            z = state.index(0)
            for n in self.get_neighbors(z):
                s = list(state)
                s[z], s[n] = s[n], s[z]
                heapq.heappush(pq, (cost + 1 + h(s), tuple(s), path + [n]))

    def animate_solution(self, path):
        for move in path:
            if self.game_over: break
            z = self.tiles.index(0)
            val = self.tiles[move]
            
            self.animate_slide(val, move, z)
            self.swap(z, move)
            self.moves += 1
            self.update_info()
            self.draw() 
            time.sleep(0.05) 
            
        self.is_animating = False
        self.check_win()

    def check_win(self):
        if self.tiles == list(range(1, 9)) + [0]:
            self.game_over = True
            self.is_animating = False
            
            self.canvas.create_rectangle(0, 0, SIZE*TILE_SIZE, SIZE*TILE_SIZE,
                                         fill="black", stipple="gray50")

            self.canvas.create_text(SIZE*TILE_SIZE/2, SIZE*TILE_SIZE/2 - 20,
                                    text="🎉 PUZZLE SOLVED! 🎉",
                                    font=("Segoe UI", 28, "bold"),
                                    fill="#00ffcc", tags="win_text")

            elapsed = int(time.time() - self.start_time)
            self.canvas.create_text(SIZE*TILE_SIZE/2, SIZE*TILE_SIZE/2 + 30,
                                    text=f"Moves: {self.moves}   Time: {elapsed}s",
                                    font=("Segoe UI", 16, "bold"),
                                    fill="white", tags="win_text")
            self.start_confetti()

    def start_confetti(self):
        self.confetti = [
            [random.randint(0, SIZE*TILE_SIZE), 0,
             random.choice(["#ff4757", "#ffa502", "#2ed573", "#1e90ff", "#ffb8b8", "#feca57"]),
             random.randint(3, 7)]
            for _ in range(60)
        ]
        self.animate_confetti()

    def animate_confetti(self):
        if not self.game_over: return
        self.canvas.delete("confetti")

        for p in self.confetti:
            x, y, color, speed = p
            p[1] += speed

            if p[1] > SIZE*TILE_SIZE:
                p[1] = 0
                p[0] = random.randint(0, SIZE*TILE_SIZE)

            self.canvas.create_oval(x, y, x+8, y+8, fill=color, outline="", tags="confetti")

        self.canvas.tag_raise("win_text")
        self.root.after(40, self.animate_confetti)

    def update_timer(self):
        if not self.game_over:
            self.update_info()
        self.root.after(1000, self.update_timer)

    def set_number(self):
        if self.is_animating: return
        self.mode = "number"
        self.draw()

    def set_image(self):
        if self.is_animating: return
        self.mode = "image"
        if not self.images:
            self.select_image()
        else:
            self.draw()

    def select_image(self):
        path = filedialog.askopenfilename(filetypes=[("Images", "*.jpg *.png *.jpeg")])
        if path:
            self.load_image(path)
            self.mode = "image"
            self.draw()

    def load_image(self, path):
        try:
            img = Image.open(path).resize((SIZE*TILE_SIZE, SIZE*TILE_SIZE))
            self.images = []
            for i in range(3):
                for j in range(3):
                    box = (j*TILE_SIZE, i*TILE_SIZE, (j+1)*TILE_SIZE, (i+1)*TILE_SIZE)
                    self.images.append(ImageTk.PhotoImage(img.crop(box)))
        except Exception as e:
            print("Error loading image:", e)


# --- MAIN MENU ---
def start(mode):
    for widget in root.winfo_children():
        widget.destroy()
    Puzzle(root, mode)

root = tk.Tk()
root.geometry("600x780")
root.title("Pro AI 8-Puzzle")
root.configure(bg=BG_COLOR)
root.resizable(False, False) 

menu = tk.Frame(root, bg=BG_COLOR)
menu.pack(pady=200)

tk.Label(menu, text="8-PUZZLE PRO", font=("Segoe UI", 36, "bold"), bg=BG_COLOR, fg="#00f0ff").pack(pady=10)
tk.Label(menu, text="Powered by A* Pathfinding", font=("Segoe UI", 12), bg=BG_COLOR, fg="#e94560").pack(pady=10)

# Apply custom animated buttons to the main menu as well
AnimatedButton(menu, "🔢 NUMBER MODE", lambda: start("number"), "#2ed573", width=20).pack(pady=15)
AnimatedButton(menu, "🖼️ IMAGE MODE", lambda: start("image"), "#ffa502", width=20).pack(pady=15)

root.mainloop()