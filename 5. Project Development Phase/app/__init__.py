import os
import joblib
from flask import Flask
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Determine project base directory (parent of app package)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Define custom paths to template and static folders to match the target repository layout
template_dir = os.path.join(BASE_DIR, 'templates')
static_dir = os.path.join(BASE_DIR, 'static')

# Create Flask application instance
app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)

# Load machine learning model
MODEL_PATH = os.path.join(BASE_DIR, 'crop_model.pkl')
if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)
    print("Model loaded successfully from:", MODEL_PATH)
else:
    model = None
    print("Model file not found at:", MODEL_PATH)

# Register routes (imported here to avoid circular dependencies)
from app.api import routes
app.register_blueprint(routes.bp)
