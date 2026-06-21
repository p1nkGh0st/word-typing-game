# 👻 Word Typing Game

A console-based English word typing practice game built with Python. It fetches unpredictable, random words in real-time and provides an interactive typing test interface with live statistics tracking.

---

## 🎮 Key Features
* **Real-time Random Words**: Leverages the `random-word` library to ensure fresh and challenging words every session.
* **Case-Insensitive Input**: Automatically converts inputs to lowercase to prevent accidental penalties due to capitalization.
* **Performance Statistics**: Tracks and calculates your elapsed time, Typing Speed (WPM), and Accuracy percentage.
* **Automated Review Note**: Automatically exports any misspelled words into a local `wrong_words.txt` file at the end of the game for review.

---

## 🛠️ Tech Stack & Dependencies
* **Language**: Python 3.x
* **Libraries**: `random-word` (External), `time` (Built-in)

---

## 🚀 Getting Started

### 1. Install Dependency
Before running the game, make sure to install the required external package:
```bash
pip install random-word

### 2. Run the Game
Execute the script directly from your terminal:
```bash
python typing_game.py