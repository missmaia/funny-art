"""
Funny Art Generator - Web App
A simple website to create funny art with AI!
"""

import os
import replicate
import urllib.request
import ssl
from datetime import datetime
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

# Create SSL context to handle certificate issues
ssl_context = ssl.create_default_context()
ssl_context.check_hostname = False
ssl_context.verify_mode = ssl.CERT_NONE

# Load the API key from .env file
load_dotenv()
api_token = os.getenv("REPLICATE_API_TOKEN")
os.environ["REPLICATE_API_TOKEN"] = api_token

# Create the Flask app
app = Flask(__name__)

def cleanup_old_files():
    """Delete files older than 1 day from art and video folders"""
    import time

    folders = ["my-funny-art", "my-funny-videos"]
    one_day_ago = time.time() - (24 * 60 * 60)  # 24 hours in seconds
    deleted_count = 0

    for folder in folders:
        if not os.path.exists(folder):
            continue

        for filename in os.listdir(folder):
            filepath = os.path.join(folder, filename)

            # Skip if not a file
            if not os.path.isfile(filepath):
                continue

            # Check file age
            file_time = os.path.getmtime(filepath)
            if file_time < one_day_ago:
                try:
                    os.remove(filepath)
                    deleted_count += 1
                    print(f"Deleted old file: {filepath}")
                except Exception as e:
                    print(f"Could not delete {filepath}: {e}")

    if deleted_count > 0:
        print(f"Cleaned up {deleted_count} old files")

    return deleted_count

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
        # Clean up old files first
        cleanup_old_files()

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

        # Auto-save the image to my-funny-art folder
        try:
            # Create a filename with timestamp
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            # Clean the prompt to use in filename (first 30 chars, replace spaces)
            clean_prompt = prompt[:30].replace(" ", "-").replace("/", "-")
            filename = f"funny-art_{timestamp}_{clean_prompt}.png"
            filepath = os.path.join("my-funny-art", filename)

            # Download and save the image
            opener = urllib.request.build_opener(urllib.request.HTTPSHandler(context=ssl_context))
            urllib.request.install_opener(opener)
            urllib.request.urlretrieve(image_url, filepath)
            saved_path = filepath
        except Exception as save_error:
            # If saving fails, continue anyway
            saved_path = None
            print(f"Warning: Could not save image: {save_error}")

        # Send back the image URL
        return jsonify({
            'success': True,
            'image_url': image_url,
            'model': selected_model['name'],
            'saved_to': saved_path
        })

    except Exception as e:
        return jsonify({'error': f'Something went wrong: {str(e)}'}), 500

@app.route('/generate-video', methods=['POST'])
def generate_video():
    """Generate video based on user's prompt"""
    try:
        # Clean up old files first
        cleanup_old_files()

        # Get the data from the form
        data = request.json
        prompt = data.get('prompt')
        duration = data.get('duration', 5)  # Default 5 seconds
        resolution = data.get('resolution', '540')  # Default 540p

        # Check if prompt is filled in
        if not prompt:
            return jsonify({'error': 'Please enter a description for your video'}), 400

        # Generate the video using PixVerse v4
        output = replicate.run(
            "pixverse/pixverse-v4",
            input={
                "prompt": prompt,
                "duration": int(duration),
                "resolution": resolution,
                "motion_strength": "normal"
            }
        )

        # Get the video URL
        if isinstance(output, list):
            video_url = output[0]
        else:
            video_url = output

        # Auto-save the video to my-funny-videos folder
        try:
            # Create a filename with timestamp
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            # Clean the prompt to use in filename (first 30 chars, replace spaces)
            clean_prompt = prompt[:30].replace(" ", "-").replace("/", "-")
            filename = f"funny-video_{timestamp}_{clean_prompt}.mp4"
            filepath = os.path.join("my-funny-videos", filename)

            # Download and save the video
            opener = urllib.request.build_opener(urllib.request.HTTPSHandler(context=ssl_context))
            urllib.request.install_opener(opener)
            urllib.request.urlretrieve(video_url, filepath)
            saved_path = filepath
        except Exception as save_error:
            # If saving fails, continue anyway
            saved_path = None
            print(f"Warning: Could not save video: {save_error}")

        # Send back the video URL
        return jsonify({
            'success': True,
            'video_url': video_url,
            'saved_to': saved_path
        })

    except Exception as e:
        return jsonify({'error': f'Something went wrong: {str(e)}'}), 500

if __name__ == '__main__':
    print("🎨 Starting Funny Art Generator! 🎨")
    print("Open your browser and go to: http://localhost:5000")
    print()
    app.run(debug=True, port=5000)
