"""
Pathfinding scenarios and graphs
"""

def get_scenarios():
    """Get all available scenarios"""
    return [
        {
            'id': 'simple',
            'name': 'Simple Grid',
            'description': 'Basic 5x5 grid for testing',
            'start': 'A1',
            'goal': 'E5'
        },
        {
            'id': 'maze',
            'name': 'Maze',
            'description': 'Complex maze with obstacles',
            'start': 'Start',
            'goal': 'End'
        },
        {
            'id': 'city',
            'name': 'City Map',
            'description': 'Urban navigation with traffic',
            'start': 'Home',
            'goal': 'Work'
        }
    ]

def get_scenario_by_id(scenario_id: str):
    """Get a specific scenario with its graph"""
    scenarios = {
        'simple': create_simple_grid(),
        'maze': create_maze(),
        'city': create_city_map()
    }
    return scenarios.get(scenario_id)

def create_simple_grid():
    """Create a simple 5x5 grid"""
    return {
        'id': 'simple',
        'name': 'Simple Grid',
        'start': 'A1',
        'goal': 'E5',
        'graph': {
            'nodes': [
                {'id': f'{chr(65+i)}{j+1}', 'x': j*100 + 50, 'y': i*100 + 50}
                for i in range(5) for j in range(5)
            ],
            'edges': generate_grid_edges(5, 5)
        }
    }

def create_maze():
    """Create a maze scenario"""
    return {
        'id': 'maze',
        'name': 'Maze',
        'start': 'Start',
        'goal': 'End',
        'graph': {
            'nodes': [
                {'id': 'Start', 'x': 50, 'y': 50},
                {'id': 'A', 'x': 150, 'y': 50},
                {'id': 'B', 'x': 250, 'y': 50},
                {'id': 'C', 'x': 150, 'y': 150},
                {'id': 'D', 'x': 250, 'y': 150},
                {'id': 'End', 'x': 350, 'y': 250}
            ],
            'edges': [
                {'from': 'Start', 'to': 'A', 'cost': 1},
                {'from': 'A', 'to': 'B', 'cost': 1},
                {'from': 'A', 'to': 'C', 'cost': 2},
                {'from': 'B', 'to': 'D', 'cost': 1},
                {'from': 'C', 'to': 'D', 'cost': 1},
                {'from': 'D', 'to': 'End', 'cost': 2}
            ]
        }
    }

def create_city_map():
    """Create a city map scenario"""
    return {
        'id': 'city',
        'name': 'City Map',
        'start': 'Home',
        'goal': 'Work',
        'graph': {
            'nodes': [
                {'id': 'Home', 'x': 50, 'y': 200},
                {'id': 'Store', 'x': 150, 'y': 100},
                {'id': 'Park', 'x': 150, 'y': 300},
                {'id': 'School', 'x': 250, 'y': 200},
                {'id': 'Work', 'x': 350, 'y': 200}
            ],
            'edges': [
                {'from': 'Home', 'to': 'Store', 'cost': 3},
                {'from': 'Home', 'to': 'Park', 'cost': 2},
                {'from': 'Store', 'to': 'School', 'cost': 2},
                {'from': 'Park', 'to': 'School', 'cost': 3},
                {'from': 'School', 'to': 'Work', 'cost': 2}
            ]
        }
    }

def generate_grid_edges(rows: int, cols: int):
    """Generate edges for a grid"""
    edges = []
    for i in range(rows):
        for j in range(cols):
            current = f'{chr(65+i)}{j+1}'
            # Right
            if j < cols - 1:
                edges.append({
                    'from': current,
                    'to': f'{chr(65+i)}{j+2}',
                    'cost': 1
                })
            # Down
            if i < rows - 1:
                edges.append({
                    'from': current,
                    'to': f'{chr(65+i+1)}{j+1}',
                    'cost': 1
                })
    return edges