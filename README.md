# Tic-Tac-Toe vs Computer (Web Version)

A fun, interactive Tic-Tac-Toe game where you play against a smart computer opponent directly in your web browser.

## 🎮 Features

*   **Smart Computer Opponent:** The computer tries to win, blocks your moves, or plays strategically.
*   **Web Interface:** Clean and responsive UI built with HTML, CSS, and JavaScript.
*   **Live Scoreboard:** Tracks your wins, computer wins, and total games played during the session.
*   **Celebration Effects:**
    *   🎉 **Confetti Explosion:** A visual confetti shower when someone wins.
    *   🔊 **Sound Effects:** Crowd cheering and applause audio plays on victory.
*   **Auto-Reset:** The game automatically resets 2 seconds after a match ends, so you can keep playing continuously.

## 🚀 How to Run Locally

Follow these steps to set up and play the game on your own machine.

### Prerequisites
*   Python 3 installed on your system.

### Installation & Setup

1.  **Navigate to the project directory:**
    ```bash
    cd tic-tac-toe-app
    ```

2.  **Create a Virtual Environment (Recommended):**
    ```bash
    python3 -m venv venv
    ```

3.  **Install Dependencies:**
    Install all required packages from `requirements.txt`:
    ```bash
    ./venv/bin/pip install -r requirements.txt
    ```

### Running the Game

1.  **Start the Server:**
    ```bash
    ./venv/bin/python app.py
    ```

2.  **Play:**
    Open your web browser and go to:
    [http://127.0.0.1:5555](http://127.0.0.1:5555)

## 🛠️ Built With

*   **Backend:** Python (Flask)
*   **Frontend:** HTML, CSS, JavaScript
*   **Libraries:**
    *   `canvas-confetti` (for the celebration animation)

## 📝 Notes
*   The game runs on port `5555` by default to avoid conflicts with other common services.
*   The scoreboard resets if you refresh the browser page.
