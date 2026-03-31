from flask import Flask, render_template, request, flash, redirect, url_for, session
import urllib.parse
import os
from werkzeug.utils import secure_filename
from takedown import TakedownAI

try:
    from PIL import Image, ImageFilter, ImageOps
except ImportError:
    pass # Will be installed by the command

app = Flask(__name__)
app.config['SECRET_KEY'] = 'visionary-ai-secret-key'
app.config['UPLOAD_FOLDER'] = 'static/uploads'

# Ensure the upload folder exists safely
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


# ==================================================
# 🛡️ THE WEB APPLICATION FIREWALL (WAF)
security = TakedownAI(app)
# ==================================================

@app.route('/')
def launchpad():
    return render_template('launchpad.html')

@app.route('/booking', methods=['GET', 'POST'])
def index():
    # Passenger Authentication Hub
    if request.method == 'POST' and 'login_action' in request.form:
        session.clear() # Clear any old bad sessions
        pid = request.form.get('passenger_id')
        pin = request.form.get('access_pin')
        
        if pid == 'sinan' and pin == '0000':
            session['passenger_auth'] = True
            flash('🎟️ ID: SINAN - Identity Verified. Access Granted.', 'success')
            return redirect(url_for('index'))
        else:
            flash('❌ Authentication Critical failure. Access Denied.', 'error')
            return redirect(url_for('index'))

    # Logout handler
    if 'logout' in request.args:
        session.pop('passenger_auth', None)
        return redirect(url_for('index'))

    auth_status = session.get('passenger_auth', False)
    
    # Simulation: Mock data for the presentation
    search_triggered = request.args.get('from') is not None and auth_status
    mock_buses = [
        {"bus": "Kerala Swift G104", "time": "08:15 AM", "price": "₹450", "seats": "12 Left"},
        {"bus": "Minnal Super Express", "time": "10:30 AM", "price": "₹680", "seats": "4 Left"},
        {"bus": "Garuda Premium", "time": "01:20 PM", "price": "₹1250", "seats": "26 Left"}
    ] if search_triggered else []
    
    return render_template('index.html', buses=mock_buses, search_triggered=search_triggered, authenticated=auth_status)

@app.route('/generate', methods=['GET', 'POST'])
def generate():
    image_url = None
    prompt = ""
    if request.method == 'POST':
        prompt = request.form.get('prompt', '')
        if prompt:
            encoded_prompt = urllib.parse.quote(prompt)
            image_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}"
            flash(f'✨ Generation successful for: "{prompt}"', 'success')
            
    return render_template('generate.html', image_url=image_url, prompt=prompt)

@app.route('/process', methods=['GET', 'POST'])
def process():
    processed_url = None
    
    if request.method == 'POST':
        # 🛡️ Takedown AI Sentinel automatically intercepts the 'filter_type' parameter!
        # If a hacker manipulates the dropdown to send an SQLi payload, the Sentinel catches it instantly.
        filter_type = request.form.get('filter_type', 'grayscale')
        
        file = request.files.get('image')
        if file and file.filename != '':
            filename = secure_filename(file.filename)
            input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(input_path)
            
            try:
                img = Image.open(input_path)
                
                # Apply Image Processing Filters
                if filter_type == 'grayscale':
                    img = ImageOps.grayscale(img)
                elif filter_type == 'blur':
                    img = img.filter(ImageFilter.GaussianBlur(10))
                elif filter_type == 'contour':
                    img = img.filter(ImageFilter.CONTOUR)
                elif filter_type == 'edges':
                    img = img.filter(ImageFilter.FIND_EDGES)
                    
                output_filename = "processed_" + filename
                output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
                
                # Convert RGBA to RGB to save as JPEG safely
                if img.mode in ("RGBA", "P"):
                    img = img.convert("RGB")
                    
                img.save(output_path)
                processed_url = url_for('static', filename='uploads/' + output_filename)
                flash(f'✅ Image successfully processed with "{filter_type}" filter!', 'success')
            except Exception as e:
                flash(f'❌ Error processing image: {str(e)}', 'error')
                
    return render_template('process.html', processed_url=processed_url)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
