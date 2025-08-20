"""
Route registration and blueprint management
"""

from flask import render_template, jsonify
from data import get_visualizations

def register_routes(app):
    """Register all routes and blueprints"""
    
    # Register blueprints
    register_blueprints(app)
    
    # Register main routes
    @app.route('/')
    def index():
        return render_template('dashboard.html')
    
    @app.route('/api/status')
    def status():
        return jsonify({
            'status': 'ok',
            'app': app.config['APP_NAME']
        })
    
    @app.route('/api/visualizations')
    def visualizations():
        return jsonify(get_visualizations())
    
    @app.errorhandler(404)
    def not_found(e):
        return render_template('404.html'), 404
    
    # Context processor for templates
    @app.context_processor
    def inject_globals():
        return {
            'config': app.config,
            'visualizations': get_visualizations()
        }

def register_blueprints(app):
    """Register all module blueprints"""
    try:
        from modules.pathfinding import pathfinding_bp
        app.register_blueprint(pathfinding_bp, url_prefix='/pathfinding')
    except ImportError:
        pass
    
    try:
        from modules.minimax import minimax_bp
        app.register_blueprint(minimax_bp, url_prefix='/minimax')
    except ImportError:
        pass
    
    # Add more blueprints here as you create them