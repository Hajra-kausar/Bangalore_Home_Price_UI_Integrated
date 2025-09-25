from waitress import serve
from server import app  # Replace 'server' with your actual Flask filename (no .py)

serve(app, host='0.0.0.0', port=5000)