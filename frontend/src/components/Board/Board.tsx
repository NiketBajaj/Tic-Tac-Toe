import React from 'react';
import Cell from '../Cell';
import type { Player } from '../../types/game.types';
import './Board.css';

interface BoardProps {
  board: Player[];
  onCellClick: (index: number) => void;
  disabled: boolean;
}

const Board: React.FC<BoardProps> = ({ board, onCellClick, disabled }) => {
  return (
    <div className="board">
      {board.map((cell, index) => (
        <Cell
          key={index}
          value={cell}
          onClick={() => onCellClick(index)}
          disabled={disabled}
        />
      ))}
    </div>
  );
};

export default Board;
