/**
 * Type definitions for Tic-Tac-Toe game.
 */

export type Player = 'X' | 'O' | '';

export type Winner = 'X' | 'O' | 'Draw' | null;

export type Difficulty = 'easy' | 'medium' | 'hard';

export interface GameState {
  board: Player[];
  current_player: Player;
  game_over: boolean;
  winner: Winner;
}

export interface Score {
  playerWins: number;
  computerWins: number;
  draws: number;
  totalGames: number;
}

export interface MoveResponse extends GameState {
  error?: string;
}

export interface ResetResponse {
  status: string;
  game: GameState;
}
