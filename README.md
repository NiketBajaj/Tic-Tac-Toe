# Tic-Tac-Toe (Refactored)

A modern, full-stack Tic-Tac-Toe game with intelligent AI opponent. Built with Flask (Python) backend and React + TypeScript frontend.

## Features

### Game Features
- **Play against AI** with three difficulty levels:
  - **Easy**: Random moves
  - **Medium**: Strategic gameplay (blocks wins, takes center)
  - **Hard**: Minimax algorithm (unbeatable)
- **Live Scoreboard** tracking wins, draws, and total games
- **Confetti Celebration** with sound effects on win
- **Auto-reset** after each game (2 seconds)
- **Responsive Design** works on all screen sizes

### Technical Features
- **Clean Architecture** with separation of concerns
- **Type Safety** with TypeScript
- **Component-Based** React architecture
- **RESTful API** with proper error handling
- **Session Management** for game state persistence
- **CORS Support** for local development

## Technology Stack

### Backend
- **Python 3.x**
- **Flask 3.0.0** - Web framework
- **Flask-CORS 4.0.0** - Cross-origin resource sharing

### Frontend
- **React 18.2.0** - UI library
- **TypeScript 5.1.3** - Type safety
- **Vite** - Build tool and dev server
- **canvas-confetti** - Celebration animations

## Project Structure

```
tic-tac-toe-refactored/
├── backend/
│   ├── app/
│   │   ├── models/
│   │   │   └── game.py              # Game logic and state
│   │   ├── services/
│   │   │   └── ai_service.py        # AI algorithms (minimax, strategic)
│   │   ├── routes/
│   │   │   └── game_routes.py       # API endpoints
│   │   ├── utils/
│   │   │   └── validators.py        # Input validation
│   │   └── __init__.py              # Flask app factory
│   ├── run.py                        # Application entry point
│   ├── requirements.txt              # Python dependencies
│   └── .gitignore
│
└── frontend/
    ├── src/
    │   ├── components/
    │   │   ├── Board/               # Game board grid
    │   │   ├── Cell/                # Individual cell
    │   │   ├── Scoreboard/          # Score display
    │   │   └── StatusMessage/       # Game status
    │   ├── services/
    │   │   └── gameService.ts       # API communication
    │   ├── types/
    │   │   └── game.types.ts        # TypeScript interfaces
    │   ├── utils/
    │   │   └── confetti.ts          # Celebration effects
    │   ├── App.tsx                  # Main app component
    │   ├── App.css                  # App styles
    │   └── index.css                # Global styles
    ├── package.json
    └── vite.config.ts
```

## Getting Started

### Prerequisites
- **Python 3.8+**
- **Node.js 14+**
- **npm** or **yarn**

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python3 -m venv venv
```

3. Activate virtual environment:
```bash
# On macOS/Linux
source venv/bin/activate

# On Windows
venv\Scripts\activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run the Flask server:
```bash
python run.py
```

The backend will run on **http://localhost:5555**

### Frontend Setup

1. Navigate to frontend directory (in a new terminal):
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will run on **http://localhost:5173**

### Access the Game

Open your browser and navigate to **http://localhost:5173**

## API Endpoints

### GET `/api/game/state`
Get current game state.

**Response:**
```json
{
  "board": ["X", "", "O", ...],
  "current_player": "X",
  "game_over": false,
  "winner": null
}
```

### POST `/api/game/move`
Make a player move.

**Request:**
```json
{
  "index": 0
}
```

**Response:**
```json
{
  "board": ["X", "", "O", ...],
  "current_player": "O",
  "game_over": false,
  "winner": null
}
```

### POST `/api/game/reset`
Reset the game.

**Response:**
```json
{
  "status": "reset",
  "game": { ... }
}
```

### POST `/api/game/difficulty`
Set AI difficulty level.

**Request:**
```json
{
  "difficulty": "hard"
}
```

## Architecture

### Backend Architecture

**Models** (`app/models/game.py`)
- `Game` class manages board state and game logic
- Validates moves
- Checks for winners
- Maintains game state

**Services** (`app/services/ai_service.py`)
- `AIService` implements three difficulty levels
- Minimax algorithm for hard difficulty
- Strategic logic for medium difficulty
- Random moves for easy difficulty

**Routes** (`app/routes/game_routes.py`)
- RESTful API endpoints
- Session-based state management
- Error handling and validation

**Utilities** (`app/utils/validators.py`)
- Input validation
- Type checking
- Error messages

### Frontend Architecture

**Components**
- **Cell**: Individual board cell with animations
- **Board**: 3x3 grid of cells
- **Scoreboard**: Score tracking display
- **StatusMessage**: Current game status

**Services**
- **gameService**: API communication layer
- Handles all HTTP requests
- Error handling

**Types**
- TypeScript interfaces for type safety
- Shared types between components

**Utils**
- Confetti celebration animations
- Sound effects

## Development

### Running Tests (Future)
```bash
# Backend
cd backend
pytest

# Frontend
cd frontend
npm test
```

### Building for Production

**Backend:**
```bash
# Set production environment
export FLASK_ENV=production
python run.py
```

**Frontend:**
```bash
cd frontend
npm run build
```

## Key Improvements from Original

### Code Quality
- ✅ **Separation of Concerns**: MVC architecture
- ✅ **Type Safety**: Full TypeScript implementation
- ✅ **Error Handling**: Proper validation and error messages
- ✅ **Reusable Components**: Modular React components
- ✅ **Clean Code**: Well-documented, maintainable code

### Features
- ✅ **Multiple Difficulty Levels**: Easy, Medium, Hard
- ✅ **Better AI**: Minimax algorithm for unbeatable opponent
- ✅ **Session Management**: Thread-safe state management
- ✅ **Responsive Design**: Works on all devices
- ✅ **Better UX**: Smooth animations and feedback

### Architecture
- ✅ **Scalable**: Easy to add new features
- ✅ **Maintainable**: Clear structure and documentation
- ✅ **Testable**: Proper separation allows easy testing
- ✅ **Modern Stack**: Latest technologies and best practices

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

MIT License

## Author

Niket Bajaj

## Acknowledgments

- Original codebase refactored for better architecture
- Inspired by classic Tic-Tac-Toe with modern web technologies
- AI implementation based on minimax algorithm
