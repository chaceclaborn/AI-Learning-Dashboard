"""
COMP 6600 - Algorithm Visualization Dashboard
==============================================
Main entry point - kept minimal and clean
"""

from flask import Flask
from flask_cors import CORS
from config import Config
from routes import register_routes

# Create app
app = Flask(__name__)
CORS(app)

# Load config
app.config.from_object(Config)

# Register all routes and blueprints
register_routes(app)

if __name__ == '__main__':
    app.run(debug=True, port=5000)