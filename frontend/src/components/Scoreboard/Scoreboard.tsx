import React from 'react';
import type { Score } from '../../types/game.types';
import './Scoreboard.css';

interface ScoreboardProps {
  score: Score;
}

const Scoreboard: React.FC<ScoreboardProps> = ({ score }) => {
  return (
    <div className="scoreboard">
      <span className="score-item">
        Player (X): <span className="score-value x-score">{score.playerWins}</span>
      </span>
      <span className="score-item">
        Computer (O): <span className="score-value o-score">{score.computerWins}</span>
      </span>
      <span className="score-item">
        Draws: <span className="score-value">{score.draws}</span>
      </span>
      <span className="score-item">
        Total Games: <span className="score-value">{score.totalGames}</span>
      </span>
    </div>
  );
};

export default Scoreboard;
