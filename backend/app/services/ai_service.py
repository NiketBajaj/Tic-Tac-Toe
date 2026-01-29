"""AI service for computer opponent logic."""

import random
from typing import Optional
from app.models.game import Game


class AIService:
    """Service to handle AI opponent moves."""

    def __init__(self, difficulty: str = "medium"):
        """
        Initialize AI service.

        Args:
            difficulty: AI difficulty level ('easy', 'medium', 'hard')
        """
        self.difficulty = difficulty

    def get_best_move(self, game: Game) -> Optional[int]:
        """
        Get the best move for the computer.

        Args:
            game: The current game state

        Returns:
            Optional[int]: The best move position, or None if no moves available
        """
        available = game.get_available_moves()
        if not available:
            return None

        if self.difficulty == "hard":
            return self._minimax_move(game, available)
        elif self.difficulty == "medium":
            return self._strategic_move(game, available)
        else:
            return self._random_move(available)

    def _minimax_move(self, game: Game, available: list[int]) -> int:
        """
        Use minimax algorithm for optimal move.

        Args:
            game: The current game state
            available: List of available positions

        Returns:
            int: The optimal move position
        """
        best_score = float('-inf')
        best_move = available[0]

        for move in available:
            # Try the move
            game.board[move] = "O"
            score = self._minimax(game, 0, False)
            game.board[move] = ""  # Undo the move
            # Reset game state
            game.game_over = False
            game.winner = None

            if score > best_score:
                best_score = score
                best_move = move

        return best_move

    def _minimax(self, game: Game, depth: int, is_maximizing: bool) -> int:
        """
        Minimax algorithm implementation.

        Args:
            game: The current game state
            depth: Current depth in the game tree
            is_maximizing: Whether this is a maximizing player

        Returns:
            int: The score for this game state
        """
        # Check for terminal states
        winner = None
        for a, b, c in game.WINNING_COMBINATIONS:
            if game.board[a] and game.board[a] == game.board[b] == game.board[c]:
                winner = game.board[a]
                break

        if not winner and "" not in game.board:
            winner = "Draw"

        # Base cases
        if winner == "O":
            return 10 - depth
        elif winner == "X":
            return depth - 10
        elif winner == "Draw":
            return 0

        available = [i for i, cell in enumerate(game.board) if cell == ""]

        if is_maximizing:
            max_score = float('-inf')
            for move in available:
                game.board[move] = "O"
                score = self._minimax(game, depth + 1, False)
                game.board[move] = ""
                max_score = max(score, max_score)
            return max_score
        else:
            min_score = float('inf')
            for move in available:
                game.board[move] = "X"
                score = self._minimax(game, depth + 1, True)
                game.board[move] = ""
                min_score = min(score, min_score)
            return min_score

    def _strategic_move(self, game: Game, available: list[int]) -> int:
        """
        Strategic AI: try to win, block opponent, take center, or random.
        Medium difficulty - makes some mistakes to be beatable.

        Args:
            game: The current game state
            available: List of available positions

        Returns:
            int: The chosen move position
        """
        # 30% chance to make a random move (makes it easier)
        if random.random() < 0.3:
            return random.choice(available)

        # 1. Try to win
        for move in available:
            game.board[move] = "O"
            if game.check_winner() == "O":
                game.board[move] = ""
                game.game_over = False
                game.winner = None
                return move
            game.board[move] = ""
            game.game_over = False
            game.winner = None

        # 2. Block player from winning (70% of the time)
        if random.random() < 0.7:
            for move in available:
                game.board[move] = "X"
                if game.check_winner() == "X":
                    game.board[move] = ""
                    game.game_over = False
                    game.winner = None
                    return move
                game.board[move] = ""
                game.game_over = False
                game.winner = None

        # 3. Take center if available (60% of the time)
        if 4 in available and random.random() < 0.6:
            return 4

        # 4. Random move
        return random.choice(available)

    def _random_move(self, available: list[int]) -> int:
        """
        Make a random move.

        Args:
            available: List of available positions

        Returns:
            int: Random move position
        """
        return random.choice(available)
