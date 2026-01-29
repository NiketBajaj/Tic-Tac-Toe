import React from 'react';
import type { Winner } from '../../types/game.types';
import './StatusMessage.css';

interface StatusMessageProps {
  gameOver: boolean;
  winner: Winner;
}

const StatusMessage: React.FC<StatusMessageProps> = ({ gameOver, winner }) => {
  const getMessage = (): string => {
    if (!gameOver) {
      return 'Your turn (X)';
    }

    if (winner === 'Draw') {
      return "It's a Draw!";
    }

    if (winner === 'X') {
      return 'You Win!';
    }

    if (winner === 'O') {
      return 'Computer Wins!';
    }

    return '';
  };

  const getClassName = (): string => {
    if (!gameOver) return 'status-message';

    if (winner === 'X') return 'status-message win';
    if (winner === 'O') return 'status-message lose';
    return 'status-message draw';
  };

  return <div className={getClassName()}>{getMessage()}</div>;
};

export default StatusMessage;
