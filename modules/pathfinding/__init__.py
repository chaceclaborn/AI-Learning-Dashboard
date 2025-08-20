# Module initialization
"""
Pathfinding module blueprint
"""

from flask import Blueprint, render_template, jsonify
from .algorithms import run_pathfinding
from .scenarios import get_scenarios

pathfinding_bp = Blueprint('pathfinding', __name__)

@pathfinding_bp.route('/')
def index():
    """Pathfinding visualization page"""
    return render_template('pathfinding/index.html')

@pathfinding_bp.route('/api/scenarios')
def scenarios():
    """Get available scenarios"""
    return jsonify(get_scenarios())

@pathfinding_bp.route('/api/simulate/<scenario_id>/<algorithm>')
def simulate(scenario_id, algorithm):
    """Run pathfinding simulation"""
    result = run_pathfinding(scenario_id, algorithm)
    return jsonify(result)