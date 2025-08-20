"""
Data and metadata for visualizations
"""

def get_visualizations():
    """Get list of all available visualizations"""
    return [
        {
            'id': 'pathfinding',
            'name': 'Search & Pathfinding',
            'description': 'A*, Dijkstra, BFS, DFS, Greedy, and other search algorithms',
            'icon': '🔍',
            'url': '/pathfinding',
            'status': 'complete',
            'algorithms': ['A*', 'Dijkstra', 'BFS', 'DFS', 'Greedy', 'Bidirectional', 'Hill Climbing']
        },
        {
            'id': 'minimax',
            'name': 'Minimax Algorithm',
            'description': 'Game tree search with alpha-beta pruning',
            'icon': '🎮',
            'url': '/minimax',
            'status': 'active',
            'algorithms': ['Minimax', 'Alpha-Beta Pruning']
        },
        # Add more ONLY when they're actually implemented
    ]