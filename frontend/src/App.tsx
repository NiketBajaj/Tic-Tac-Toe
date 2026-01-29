import { useState, useEffect } from 'react';
import Board from './components/Board';
import Scoreboard from './components/Scoreboard';
import StatusMessage from './components/StatusMessage';
import gameService from './services/gameService';
import { triggerWinCelebration } from './utils/confetti';
import type { GameState, Score, Difficulty } from './types/game.types';
import './App.css';

function App() {
  const [gameState, setGameState] = useState<GameState>({
    board: Array(9).fill(''),
    current_player: 'X',
    game_over: false,
    winner: null,
  });

  const [score, setScore] = useState<Score>({
    playerWins: 0,
    computerWins: 0,
    draws: 0,
    totalGames: 0,
  });

  const [difficulty, setDifficulty] = useState<Difficulty>('medium');
  const [isProcessing, setIsProcessing] = useState(false);

  useEffect(() => {
    loadGameState();
  }, []);

  const loadGameState = async () => {
    try {
      const state = await gameService.getGameState();
      setGameState(state);
    } catch (error) {
      console.error('Failed to load game state:', error);
    }
  };

  const handleCellClick = async (index: number) => {
    if (isProcessing || gameState.game_over || gameState.board[index]) {
      return;
    }

    setIsProcessing(true);

    try {
      const response = await gameService.makeMove(index);
      setGameState(response);

      if (response.game_over && response.winner) {
        updateScore(response.winner);

        if (response.winner !== 'Draw') {
          triggerWinCelebration();
        }

        // Auto reset after 2 seconds
        setTimeout(() => {
          handleReset();
        }, 2000);
      }
    } catch (error) {
      console.error('Failed to make move:', error);
    } finally {
      setIsProcessing(false);
    }
  };

  const handleReset = async () => {
    try {
      const response = await gameService.resetGame();
      setGameState(response.game);
    } catch (error) {
      console.error('Failed to reset game:', error);
    }
  };

  const handleDifficultyChange = async (newDifficulty: Difficulty) => {
    try {
      await gameService.setDifficulty(newDifficulty);
      setDifficulty(newDifficulty);
      handleReset();
    } catch (error) {
      console.error('Failed to change difficulty:', error);
    }
  };

  const updateScore = (winner: string) => {
    setScore((prevScore) => {
      const newScore = { ...prevScore };
      newScore.totalGames += 1;

      if (winner === 'X') {
        newScore.playerWins += 1;
      } else if (winner === 'O') {
        newScore.computerWins += 1;
      } else if (winner === 'Draw') {
        newScore.draws += 1;
      }

      return newScore;
    });
  };

  return (
    <div className="app">
      <h1>Tic Tac Toe vs Computer</h1>

      <div className="difficulty-selector">
        <label>Difficulty: </label>
        {(['easy', 'medium', 'hard'] as Difficulty[]).map((level) => (
          <button
            key={level}
            onClick={() => handleDifficultyChange(level)}
            className={`difficulty-button ${difficulty === level ? 'active' : ''}`}
          >
            {level.charAt(0).toUpperCase() + level.slice(1)}
          </button>
        ))}
      </div>

      <Scoreboard score={score} />

      <Board
        board={gameState.board}
        onCellClick={handleCellClick}
        disabled={isProcessing || gameState.game_over}
      />

      <StatusMessage gameOver={gameState.game_over} winner={gameState.winner} />

      <button onClick={handleReset} className="reset-button">
        Restart Game
      </button>
    </div>
  );
}

export default App;
