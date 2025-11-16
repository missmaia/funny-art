"""
Funny Art Generator - Web App
A simple website to create funny art with AI!
"""

import os
import replicate
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

# Load the API key from .env file
load_dotenv()
api_token = os.getenv("REPLICATE_API_TOKEN")
os.environ["REPLICATE_API_TOKEN"] = api_token

# Create the Flask app
app = Flask(__name__)

# The 3 cheapest models!
MODELS = {
    "sdxl": {
        "name": "SDXL (Cheapest)",
        "cost": "$0.005",
        "id": "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b"
    },
    "lightning": {
        "name": "SDXL Lightning (Super Fast)",
        "cost": "$0.0016",
        "id": "bytedance/sdxl-lightning-4step:5599ed30703defd1d160a25a63321b4dec97101d98b4674bcc56e41f62f35637"
    },
    "flux": {
        "name": "FLUX Schnell (Best Quality)",
        "cost": "$0.003",
        "id": "black-forest-labs/flux-schnell"
    }
}

@app.route('/')
def home():
    """Show the main page"""
    return render_template('index.html', models=MODELS)

@app.route('/generate', methods=['POST'])
def generate():
    """Generate art based on user's prompt"""
    try:
        # Get the data from the form
        data = request.json
        prompt = data.get('prompt')
        model_key = data.get('model')

        # Check if everything is filled in
        if not prompt or not model_key:
            return jsonify({'error': 'Please enter a description and choose a model'}), 400

        # Get the selected model
        if model_key not in MODELS:
            return jsonify({'error': 'Invalid model selected'}), 400

        selected_model = MODELS[model_key]

        # Generate the image using Replicate
        output = replicate.run(
            selected_model['id'],
            input={"prompt": prompt}
        )

        # Get the image URL
        if isinstance(output, list):
            image_url = output[0]
        else:
            image_url = output

        # Send back the image URL
        return jsonify({
            'success': True,
            'image_url': image_url,
            'model': selected_model['name']
        })

    except Exception as e:
        return jsonify({'error': f'Something went wrong: {str(e)}'}), 500

if __name__ == '__main__':
    print("🎨 Starting Funny Art Generator! 🎨")
    print("Open your browser and go to: http://localhost:5000")
    print()
    app.run(debug=True, port=5000)
