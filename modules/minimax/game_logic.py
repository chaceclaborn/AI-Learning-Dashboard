"""
Minimax algorithm implementation
"""

import random
from typing import Dict, List, Optional

def create_game_tree(depth: int) -> Dict:
    """
    Create a game tree for visualization
    
    Args:
        depth: Depth of the tree
        
    Returns:
        Tree structure for visualization
    """
    if depth > 4:
        depth = 4  # Limit depth for performance
    
    tree = {
        'id': 'root',
        'value': None,
        'player': 'MAX',
        'children': []
    }
    
    _build_tree(tree, depth, True)
    return tree

def _build_tree(node: Dict, depth: int, is_max: bool):
    """Recursively build game tree"""
    if depth == 0:
        # Leaf node - assign random value
        node['value'] = random.randint(-10, 10)
        node['children'] = []
        return
    
    # Create 2-3 children per node
    num_children = random.randint(2, 3)
    for i in range(num_children):
        child = {
            'id': f"{node['id']}-{i}",
            'value': None,
            'player': 'MAX' if not is_max else 'MIN',
            'children': []
        }
        node['children'].append(child)
        _build_tree(child, depth - 1, not is_max)

def run_minimax(algorithm: str) -> Dict:
    """
    Run minimax or alpha-beta pruning
    
    Args:
        algorithm: 'minimax' or 'alphabeta'
        
    Returns:
        Solution with steps
    """
    # Create a simple game tree
    tree = create_game_tree(3)
    
    if algorithm == 'minimax':
        value, steps = minimax(tree, True)
    elif algorithm == 'alphabeta':
        value, steps = alphabeta(tree, True, float('-inf'), float('inf'))
    else:
        return {'error': 'Unknown algorithm'}
    
    return {
        'algorithm': algorithm,
        'tree': tree,
        'value': value,
        'steps': steps
    }

def minimax(node: Dict, is_max: bool) -> tuple:
    """
    Standard minimax algorithm
    
    Returns:
        (value, steps)
    """
    steps = []
    
    # Base case: leaf node
    if not node['children']:
        steps.append({
            'node': node['id'],
            'action': 'evaluate',
            'value': node['value']
        })
        return node['value'], steps
    
    if is_max:
        max_value = float('-inf')
        for child in node['children']:
            value, child_steps = minimax(child, False)
            steps.extend(child_steps)
            max_value = max(max_value, value)
            steps.append({
                'node': node['id'],
                'action': 'max',
                'value': max_value
            })
        node['value'] = max_value
        return max_value, steps
    else:
        min_value = float('inf')
        for child in node['children']:
            value, child_steps = minimax(child, True)
            steps.extend(child_steps)
            min_value = min(min_value, value)
            steps.append({
                'node': node['id'],
                'action': 'min',
                'value': min_value
            })
        node['value'] = min_value
        return min_value, steps

def alphabeta(node: Dict, is_max: bool, alpha: float, beta: float) -> tuple:
    """
    Minimax with alpha-beta pruning
    
    Returns:
        (value, steps)
    """
    steps = []
    
    # Base case: leaf node
    if not node['children']:
        steps.append({
            'node': node['id'],
            'action': 'evaluate',
            'value': node['value'],
            'alpha': alpha,
            'beta': beta
        })
        return node['value'], steps
    
    if is_max:
        max_value = float('-inf')
        for child in node['children']:
            value, child_steps = alphabeta(child, False, alpha, beta)
            steps.extend(child_steps)
            max_value = max(max_value, value)
            alpha = max(alpha, max_value)
            
            steps.append({
                'node': node['id'],
                'action': 'max',
                'value': max_value,
                'alpha': alpha,
                'beta': beta
            })
            
            if beta <= alpha:
                steps.append({
                    'node': node['id'],
                    'action': 'prune',
                    'message': f'Beta cutoff: {beta} <= {alpha}'
                })
                break
                
        node['value'] = max_value
        return max_value, steps
    else:
        min_value = float('inf')
        for child in node['children']:
            value, child_steps = alphabeta(child, True, alpha, beta)
            steps.extend(child_steps)
            min_value = min(min_value, value)
            beta = min(beta, min_value)
            
            steps.append({
                'node': node['id'],
                'action': 'min',
                'value': min_value,
                'alpha': alpha,
                'beta': beta
            })
            
            if beta <= alpha:
                steps.append({
                    'node': node['id'],
                    'action': 'prune',
                    'message': f'Alpha cutoff: {beta} <= {alpha}'
                })
                break
                
        node['value'] = min_value
        return min_value, steps