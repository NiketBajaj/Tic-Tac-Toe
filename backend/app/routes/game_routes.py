"""API routes for Tic-Tac-Toe game."""

from flask import Blueprint, jsonify, request, session
from app.models.game import Game
from app.services.ai_service import AIService
from app.utils.validators import validate_move_input, validate_difficulty

game_bp = Blueprint('game', __name__)


def get_or_create_game() -> Game:
    """Get existing game from session or create new one."""
    if 'game_state' not in session:
        game = Game()
        session['game_state'] = game.to_dict()
        return game

    # Reconstruct game from session
    game = Game()
    game_data = session['game_state']
    game.board = game_data['board']
    game.current_player = game_data['current_player']
    game.game_over = game_data['game_over']
    game.winner = game_data['winner']
    return game


def save_game(game: Game):
    """Save game state to session."""
    session['game_state'] = game.to_dict()
    session.modified = True


@game_bp.route('/api/game/state', methods=['GET'])
def get_game_state():
    """Get current game state."""
    game = get_or_create_game()
    return jsonify(game.to_dict()), 200


@game_bp.route('/api/game/move', methods=['POST'])
def make_move():
    """Make a player move and get computer response."""
    try:
        data = request.get_json()

        # Validate input
        is_valid, error, position = validate_move_input(data)
        if not is_valid:
            return jsonify({'error': error}), 400

        # Get game
        game = get_or_create_game()

        # Check if move is valid
        if not game.is_valid_move(position):
            return jsonify({'error': 'Invalid move'}), 400

        # Make player move
        game.make_move(position, "X")
        game.check_winner()

        # If game not over, make computer move
        if not game.game_over:
            difficulty = session.get('difficulty', 'medium')
            ai_service = AIService(difficulty)
            computer_move = ai_service.get_best_move(game)

            if computer_move is not None:
                game.make_move(computer_move, "O")
                game.check_winner()

        # Save game state
        save_game(game)

        return jsonify(game.to_dict()), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@game_bp.route('/api/game/reset', methods=['POST'])
def reset_game():
    """Reset the game."""
    try:
        game = Game()
        save_game(game)
        return jsonify({'status': 'reset', 'game': game.to_dict()}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@game_bp.route('/api/game/difficulty', methods=['POST'])
def set_difficulty():
    """Set AI difficulty level."""
    try:
        data = request.get_json()

        if not data or 'difficulty' not in data:
            return jsonify({'error': 'Missing difficulty field'}), 400

        difficulty = data['difficulty']

        # Validate difficulty
        is_valid, error = validate_difficulty(difficulty)
        if not is_valid:
            return jsonify({'error': error}), 400

        session['difficulty'] = difficulty
        session.modified = True

        return jsonify({'status': 'success', 'difficulty': difficulty}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500
