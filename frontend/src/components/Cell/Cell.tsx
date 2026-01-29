import React from 'react';
import type { Player } from '../../types/game.types';
import './Cell.css';

interface CellProps {
  value: Player;
  onClick: () => void;
  disabled: boolean;
}

const Cell: React.FC<CellProps> = ({ value, onClick, disabled }) => {
  const cellClass = `cell ${value ? `taken ${value.toLowerCase()}` : ''}`;

  return (
    <div
      className={cellClass}
      onClick={!disabled && !value ? onClick : undefined}
      style={{ cursor: disabled || value ? 'not-allowed' : 'pointer' }}
    >
      {value}
    </div>
  );
};

export default Cell;
