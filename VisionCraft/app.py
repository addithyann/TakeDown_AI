from flask import Flask, render_template, request, jsonify
import urllib.parse
import uuid
import time

app = Flask(__name__)

# Mock database for Gallery/History
generated_images = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/generate', methods=['POST'])
def generate_image():
    data = request.json
    base_prompt = data.get('prompt', '')
    style = data.get('style', 'Realistic')
    resolution = data.get('resolution', '1:1')

    if not base_prompt:
        return jsonify({'error': 'Prompt is required'}), 400

    # Resolution handling
    width, height = 1024, 1024 # 1:1
    if resolution == '16:9':
        width, height = 1920, 1080
    elif resolution == '9:16':
        width, height = 1080, 1920

    # Build prompt string safely bypassing broken URL parameters 
    seed = int(time.time() * 1000)
    full_prompt = f"{base_prompt}, vivid high quality {style} style masterpiece art, exact resolution {width}x{height}, unique seed {seed}"
    encoded_prompt = urllib.parse.quote(full_prompt)

    # Using Pollinations AI raw endpoint without query strings
    target_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}"
    
    # PROXY: Download the image using Python (bypasses browser Origin/Referer blocks entirely!)
    import requests
    import os
    try:
        res = requests.get(target_url, headers={'User-Agent': 'Mozilla/5.0 VisionCraft'}, timeout=30)
        res.raise_for_status()
        
        # Save it locally
        filename = f"{uuid.uuid4().hex}.jpg"
        save_path = os.path.join('static', 'renders', filename)
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        
        with open(save_path, 'wb') as f:
            f.write(res.content)
            
        local_url = f"/static/renders/{filename}"
    except Exception as e:
        print("Backend Fetch Error:", e)
        local_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}" # fallback
        
    # Save to history
    img_data = {
        'id': str(uuid.uuid4()),
        'prompt': base_prompt,
        'style': style,
        'resolution': resolution,
        'url': local_url,
        'timestamp': time.time()
    }
    generated_images.append(img_data)

    return jsonify(img_data)

@app.route('/api/gallery', methods=['GET'])
def get_gallery():
    return jsonify(generated_images[::-1])  # Newest first

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5001, debug=True)
