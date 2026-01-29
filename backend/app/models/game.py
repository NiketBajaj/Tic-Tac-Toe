"""Game model to manage Tic-Tac-Toe game state and logic."""

class Game:
    """Represents a Tic-Tac-Toe game instance."""

    WINNING_COMBINATIONS = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
        (0, 4, 8), (2, 4, 6)              # Diagonals
    ]

    def __init__(self):
        """Initialize a new game."""
        self.board = [""] * 9
        self.current_player = "X"  # X is user, O is computer
        self.game_over = False
        self.winner = None

    def make_move(self, position: int, player: str) -> bool:
        """
        Make a move on the board.

        Args:
            position: The board position (0-8)
            player: The player making the move ('X' or 'O')

        Returns:
            bool: True if move was valid, False otherwise
        """
        if not self.is_valid_move(position):
            return False

        self.board[position] = player
        return True

    def is_valid_move(self, position: int) -> bool:
        """
        Check if a move is valid.

        Args:
            position: The board position to check

        Returns:
            bool: True if move is valid, False otherwise
        """
        if self.game_over:
            return False

        if position < 0 or position > 8:
            return False

        if self.board[position] != "":
            return False

        return True

    def check_winner(self) -> str | None:
        """
        Check if there's a winner.

        Returns:
            str | None: 'X', 'O', 'Draw', or None if game continues
        """
        for a, b, c in self.WINNING_COMBINATIONS:
            if self.board[a] and self.board[a] == self.board[b] == self.board[c]:
                self.game_over = True
                self.winner = self.board[a]
                return self.winner

        if "" not in self.board:
            self.game_over = True
            self.winner = "Draw"
            return "Draw"

        return None

    def get_available_moves(self) -> list[int]:
        """
        Get list of available positions.

        Returns:
            list[int]: List of empty position indices
        """
        return [i for i, cell in enumerate(self.board) if cell == ""]

    def reset(self):
        """Reset the game to initial state."""
        self.board = [""] * 9
        self.current_player = "X"
        self.game_over = False
        self.winner = None

    def to_dict(self) -> dict:
        """
        Convert game state to dictionary.

        Returns:
            dict: Game state as dictionary
        """
        return {
            'board': self.board,
            'current_player': self.current_player,
            'game_over': self.game_over,
            'winner': self.winner
        }
