/**
 * Service for communicating with the game API.
 */

import type { GameState, MoveResponse, ResetResponse, Difficulty } from '../types/game.types';

const API_BASE_URL = 'http://localhost:5555/api/game';

class GameService {
  /**
   * Make a move on the board.
   */
  async makeMove(index: number): Promise<MoveResponse> {
    const response = await fetch(`${API_BASE_URL}/move`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      credentials: 'include',
      body: JSON.stringify({ index }),
    });

    if (!response.ok) {
      throw new Error('Failed to make move');
    }

    return response.json();
  }

  /**
   * Reset the game.
   */
  async resetGame(): Promise<ResetResponse> {
    const response = await fetch(`${API_BASE_URL}/reset`, {
      method: 'POST',
      credentials: 'include',
    });

    if (!response.ok) {
      throw new Error('Failed to reset game');
    }

    return response.json();
  }

  /**
   * Get current game state.
   */
  async getGameState(): Promise<GameState> {
    const response = await fetch(`${API_BASE_URL}/state`, {
      method: 'GET',
      credentials: 'include',
    });

    if (!response.ok) {
      throw new Error('Failed to get game state');
    }

    return response.json();
  }

  /**
   * Set AI difficulty.
   */
  async setDifficulty(difficulty: Difficulty): Promise<void> {
    const response = await fetch(`${API_BASE_URL}/difficulty`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      credentials: 'include',
      body: JSON.stringify({ difficulty }),
    });

    if (!response.ok) {
      throw new Error('Failed to set difficulty');
    }
  }
}

export default new GameService();
