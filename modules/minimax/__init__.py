"""
Minimax algorithm module
"""

from flask import Blueprint, render_template, jsonify
from .game_logic import create_game_tree, run_minimax

minimax_bp = Blueprint('minimax', __name__)

@minimax_bp.route('/')
def index():
    """Minimax visualization page"""
    return render_template('minimax/index.html')

@minimax_bp.route('/api/game_tree/<int:depth>')
def game_tree(depth):
    """Generate a game tree"""
    tree = create_game_tree(depth)
    return jsonify(tree)

@minimax_bp.route('/api/solve/<algorithm>')
def solve(algorithm):
    """Solve using minimax or alpha-beta"""
    result = run_minimax(algorithm)
    return jsonify(result)