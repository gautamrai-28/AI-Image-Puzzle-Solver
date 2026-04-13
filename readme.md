📌 Project Overview

The 8-Puzzle Game is a classic sliding puzzle consisting of a 3×3 grid with 8 numbered tiles and one empty space.

Users can:

Shuffle the puzzle
Solve it manually
Upload an image to create a custom puzzle
Let AI automatically solve the puzzle
Track moves and time taken

The project also includes animated UI elements, image-based puzzles, and AI visualization.

✨ Features

✅ Interactive GUI using Tkinter
✅ Animated buttons with hover and click effects
✅ Number-based puzzle mode
✅ Image-based puzzle mode
✅ Custom image upload support
✅ Shuffle puzzle functionality
✅ AI Auto-Solve feature
✅ Move counter and timer
✅ Solvable puzzle validation
✅ Smooth tile animations

🧠 Algorithms Used

This project integrates AI and DAA concepts:

🔹 A* Search Algorithm (AI Solver)

Used for solving the puzzle automatically.

Key Concepts:

State Space Search
Priority Queue (heapq)
Heuristic Function
Optimal Path Finding

The heuristic used is typically:

Manhattan Distance
Estimates distance from current state to goal state
🔹 Inversion Count (Solvability Check)

Before solving or shuffling, the program checks if the puzzle configuration is solvable using inversion counting.

🖥️ Technologies Used
Python
Tkinter – GUI development
Pillow (PIL) – Image processing
Heapq – Priority queue for AI search
Random – Puzzle shuffling
Time – Timer functionality
📂 Project Structure
PuzzleSolver/
│
├── puzzle.py           # Main Python program
├── sampleImage.jpg     # Sample image for puzzle
├── package.json        # (Auto-generated dependencies if present)
├── package-lock.json
├── node_modules/       # Dependencies folder
└── README.md           # Project documentation
⚙️ Installation Guide
Step 1 — Install Python

Download Python from:

https://www.python.org/downloads/

Make sure Python 3.8+ is installed.

Step 2 — Install Required Libraries

Open terminal or command prompt:

pip install pillow
Step 3 — Run the Project

Navigate to project folder:

cd PuzzleSolver

Run:

python puzzle.py
🎮 How to Use
Manual Play
Click 🔀 Shuffle
Click tiles near the empty space
Arrange numbers in correct order
Solve the puzzle manually
AI Solve Mode
Shuffle the puzzle
Click 🧠 AI Solve
Watch the AI solve automatically
Image Mode
Click 🖼️ IMAGE
Click 📂 Upload Custom
Select any image
Solve the image puzzle
🧩 Puzzle Rules

Goal State:

1 2 3
4 5 6
7 8 _
_ represents the empty space
Only tiles adjacent to the empty space can move
📊 Key Functionalities
Shuffle Function

Randomizes puzzle tiles while ensuring the puzzle remains solvable.

Click Handling

Detects tile clicks and swaps tiles if the move is valid.

AI Solve

Uses A Search* to find the shortest solution path.

Timer System

Tracks total time taken by the player.

Move Counter

Counts number of tile movements.

🧪 Sample Image Mode

You can use:

sampleImage.jpg

Or upload your own image.

Best images:

Square images
High resolution
Clear visuals
🎯 Learning Outcomes

Through this project, you will learn:

GUI development using Tkinter
AI search algorithms
Heuristic-based problem solving
State-space representation
Priority queues and optimization
Image processing in Python
Event-driven programming
🚀 Future Improvements

Possible enhancements:

Add multiple puzzle sizes (4×4, 5×5)
Add difficulty levels
Add sound effects
Add step-by-step AI visualization
Add leaderboard system
Export solution steps
📸 Screenshots (Optional)

You can add screenshots like:

Game Start Screen
AI Solving Screen
Image Puzzle Mode
Victory Screen


📜 License

This project is for educational purposes.
You may modify and use it for learning and academic work.

⭐ GitHub Tips

After adding this README:

git add .
git commit -m "Added README.md"
git push origin main