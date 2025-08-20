# COMP 6600 - Algorithm Visualizer Dashboard

A clean, modular, and scalable dashboard for visualizing various algorithms for COMP 6600.

## 🚀 Quick Start

```bash
# Install dependencies
pip install flask flask-cors

# Run the application
python app.py

# Open browser to http://localhost:5000
```

## 📁 Project Structure

```
comp6600-visualizer/
│
├── app.py                  # Main entry point (super clean!)
├── config.py              # Configuration settings
├── routes.py              # Route registration
├── data.py                # Visualization metadata
├── requirements.txt       # Dependencies
│
├── modules/               # Algorithm modules (scalable!)
│   ├── pathfinding/      # Pathfinding module
│   │   ├── __init__.py   # Blueprint & routes
│   │   ├── algorithms.py # Algorithm implementations
│   │   └── scenarios.py  # Test scenarios
│   │
│   ├── minimax/          # Minimax module
│   │   ├── __init__.py   # Blueprint & routes
│   │   └── game_logic.py # Game tree logic
│   │
│   └── [new_module]/     # Add more modules here!
│
└── templates/            # HTML templates
    ├── base.html         # Base template (DRY!)
    ├── dashboard.html    # Main dashboard
    ├── 404.html         # Error page
    ├── pathfinding/     # Module templates
    │   └── index.html
    └── minimax/
        └── index.html
```

## ✨ Features

- **Super Clean app.py**: Main file has almost nothing - just wires things together
- **Modular Design**: Each algorithm is a separate module with its own blueprint
- **DRY Principle**: Base template for consistent header/footer across all pages
- **Easy to Scale**: Add new modules by creating a folder in `modules/`
- **Consistent Styling**: Shared CSS in base template
- **RESTful API**: Each module exposes its own API endpoints

## 🎯 Adding a New Algorithm Module

1. **Create module folder**:

```bash
mkdir modules/your_algorithm
```

2. **Create `__init__.py`**:

```python
from flask import Blueprint, render_template, jsonify

your_algorithm_bp = Blueprint('your_algorithm', __name__)

@your_algorithm_bp.route('/')
def index():
    return render_template('your_algorithm/index.html')

@your_algorithm_bp.route('/api/data')
def get_data():
    return jsonify({'data': 'your data'})
```

3. **Register in `routes.py`**:

```python
from modules.your_algorithm import your_algorithm_bp
app.register_blueprint(your_algorithm_bp, url_prefix='/your_algorithm')
```

4. **Add to `data.py`**:

```python
{
    'id': 'your_algorithm',
    'name': 'Your Algorithm',
    'description': 'Description here',
    'icon': '🎯',
    'url': '/your_algorithm',
    'status': 'active',
    'algorithms': ['Algorithm 1', 'Algorithm 2']
}
```

5. **Create template** in `templates/your_algorithm/index.html` that extends `base.html`

## 🎨 Design Principles

1. **Separation of Concerns**: Each module handles its own logic
2. **DRY (Don't Repeat Yourself)**: Shared templates and styles
3. **Scalability**: Easy to add new algorithms without touching core code
4. **Clean Code**: Main app.py is minimal and readable
5. **Consistent UI**: All pages share the same header/footer/styling

## 📚 Current Modules

### ✅ Complete

- **Pathfinding**: A\*, Dijkstra, BFS, DFS visualizations

### 🚧 In Progress

- **Minimax**: Game tree search with alpha-beta pruning

### 📅 Planned

- **Genetic Algorithms**: Evolution-based optimization
- **Neural Networks**: Backpropagation visualization
- **Search Algorithms**: Hill climbing, simulated annealing
- **Machine Learning**: K-means, KNN, decision trees

## 🛠️ Configuration

Edit `config.py` to change:

- App name
- Course name
- Student name
- Port number

## 📝 Notes

- Each module is self-contained
- Templates use Jinja2 inheritance for consistency
- API endpoints follow REST conventions
- No complex dependencies - just Flask!

## 🤝 Contributing

To add a new visualization:

1. Create a new module in `modules/`
2. Add blueprint registration in `routes.py`
3. Update visualization list in `data.py`
4. Create templates extending `base.html`

The structure is designed to make adding new content as easy as possible!
