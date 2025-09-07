from flask import Flask
from dotenv import load_dotenv
import os

# Load .env if present
load_dotenv()

def create_app():
    app = Flask(__name__, static_folder='static', template_folder='templates')
    app.config['UPLOAD_FOLDER'] = os.environ.get('UPLOAD_FOLDER', 'uploads')
    app.config['MAX_CONTENT_LENGTH'] = int(os.environ.get('MAX_CONTENT_LENGTH', 5 * 1024 * 1024))
    # Register routes
    from server.routes import bp as main_bp
    app.register_blueprint(main_bp)
    return app

if __name__ == "__main__":
    app = create_app()
    # ensure uploads folder exists
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    app.run(debug=True, port=5000)
