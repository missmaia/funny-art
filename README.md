# Funny Art Generator

Create funny AI art using the cheapest text-to-image models on Replicate!

## What is this?

A simple website where you can type descriptions and AI will create funny art for you! You can choose between 3 different AI models that are fast and cheap.

## The 3 Models

1. **SDXL** - The cheapest at $0.005 per image
2. **SDXL Lightning** - Super fast at $0.0016 per image
3. **FLUX Schnell** - Best quality at $0.003 per image

## Setup Instructions

### Step 1: Get your Replicate API key

1. Go to https://replicate.com
2. Sign up or log in
3. Go to https://replicate.com/account/api-tokens
4. Copy your API token

### Step 2: Set up the project

```bash
# Install Python packages
pip install -r requirements.txt

# Create your .env file
cp .env.example .env

# Edit the .env file and paste your API key
# (Use any text editor like TextEdit, VS Code, etc.)
```

### Step 3: Run the website

```bash
python app.py
```

Then open your web browser and go to: **http://localhost:5000**

## How to Use

1. Pick which AI model you want to use (click one of the buttons)
2. Type what funny art you want to create
3. Click "Generate Art"
4. Wait a few seconds
5. Your art will appear!

## Examples of Fun Prompts

- a cat wearing sunglasses riding a skateboard
- a penguin teaching math to aliens
- a pizza slice playing guitar on stage
- a robot eating ice cream on the moon
- a dinosaur wearing a top hat at a tea party

## Troubleshooting

If you get an error:
- Make sure you copied your API key correctly into the .env file
- Make sure you installed the requirements: `pip install -r requirements.txt`
- Make sure you have internet connection (the AI runs on Replicate's servers)

## Have Fun!

Experiment with different descriptions and see what funny art you can create!
