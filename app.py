from flask import Flask, render_template, jsonify, request
import random

app = Flask(__name__)

# Game State
board = [""] * 9
current_player = "X" # X is user, O is computer
game_over = False
winner = None

def check_winner(board):
    # Winning combinations indices
    winning_combos = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8), # Rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8), # Cols
        (0, 4, 8), (2, 4, 6)             # Diagonals
    ]
    
    for a, b, c in winning_combos:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    
    if "" not in board:
        return "Draw"
    
    return None

def computer_move():
    global board
    # Simple AI:
    # 1. Check if can win
    # 2. Check if player can win and block
    # 3. Take center
    # 4. Take random available
    
    available = [i for i, x in enumerate(board) if x == ""]
    if not available:
        return

    # 1. Try to win
    for move in available:
        temp_board = board[:]
        temp_board[move] = "O"
        if check_winner(temp_board) == "O":
            board[move] = "O"
            return

    # 2. Block player
    for move in available:
        temp_board = board[:]
        temp_board[move] = "X"
        if check_winner(temp_board) == "X":
            board[move] = "O"
            return

    # 3. Take center if available
    if 4 in available:
        board[4] = "O"
        return

    # 4. Random
    move = random.choice(available)
    board[move] = "O"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/move', methods=['POST'])
def move():
    global board, game_over, winner
    
    data = request.json
    cell_index = int(data['index'])
    
    if board[cell_index] == "" and not game_over:
        # Player move
        board[cell_index] = "X"
        winner = check_winner(board)
        
        if winner:
            game_over = True
        else:
            # Computer move
            computer_move()
            winner = check_winner(board)
            if winner:
                game_over = True
                
    return jsonify({
        'board': board,
        'game_over': game_over,
        'winner': winner
    })

@app.route('/reset', methods=['POST'])
def reset():
    global board, game_over, winner
    board = [""] * 9
    game_over = False
    winner = None
    return jsonify({'status': 'reset'})

if __name__ == '__main__':
    app.run(debug=True, port=5555)
