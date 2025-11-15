from flask import Flask, render_template, request, jsonify, send_file
import requests
import base64
import time
from io import BytesIO
from PIL import Image
from utils.prompt_enhancer import PromptEnhancer

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB

# --- CONFIG ---
AUTOMATIC1111_API = "http://127.0.0.1:7860"
MODEL_CHECKPOINT = "floor_plan_model.safetensors"

# --- INITIALIZE ---
prompt_enhancer = PromptEnhancer()

# Storage for generated images
generated_images = {}

@app.route("/")
def index():
    return render_template("index.html")


# -----------------------------------------------------
# 🧪 TEST API — RETURNS A DUMMY IMAGE AFTER 10 SECONDS
# -----------------------------------------------------
@app.route("/api/test-generate", methods=["POST"])
def test_generate():
    print("[TEST] Simulating 10-second delay")
    time.sleep(1)

    with open("static/dummy.png", "rb") as f:
        dummy_data = base64.b64encode(f.read()).decode('utf-8')

    timestamp = int(time.time())
    generated_images[timestamp] = {
        "base64": dummy_data,
        "prompt": request.json.get("prompt", ""),
        "enhanced_prompt": "Dummy enhanced prompt (testing mode)",
        "params": request.json
    }

    return jsonify({
        "status": "success",
        "image_id": timestamp
    })


# -----------------------------------------------------
# 🧠 REAL GENERATE — WITH PROMPT ENHANCEMENT + SD
# -----------------------------------------------------
@app.route("/api/generate", methods=["POST"])
def generate():
    try:
        data = request.json
        
        user_prompt = data.get("prompt")
        rooms = int(data.get("rooms", 2))
        baths = int(data.get("bathrooms", 1))
        area = int(data.get("area", 1000))
        balcony = data.get("balcony") == "yes"

        if len(user_prompt.strip()) < 5:
            return jsonify({"status": "error", "message": "Prompt too short"}), 400
        
        # --- Enhance prompt ---
        enhanced = prompt_enhancer.enhance(
            base_prompt=user_prompt,
            num_rooms=rooms,
            num_bathrooms=baths,
            area_sqft=area,
            has_balcony=balcony
        )

        print("[INFO] Enhanced Prompt:", enhanced)

        # --- Stable Diffusion request ---
        img_base64 = generate_sd(enhanced)
        if img_base64 is None:
            return jsonify({"status": "error", "message": "Stable Diffusion error"}), 500
        
        timestamp = int(time.time())
        generated_images[timestamp] = {
            "base64": img_base64,
            "prompt": user_prompt,
            "enhanced_prompt": enhanced,
            "params": data
        }

        return jsonify({"status": "success", "image_id": timestamp})

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500



# -----------------------------------------------------
# 🚀 Stable Diffusion API Call
# -----------------------------------------------------
def generate_sd(prompt):
    url = f"{AUTOMATIC1111_API}/sdapi/v1/txt2img"

    payload = {
        "prompt": prompt,
        "negative_prompt": "low resolution, blurry, incorrect proportions",
        "steps": 30,
        "sampler_index": "DPM++ 2M Karras",
        "cfg_scale": 7,
        "width": 768,
        "height": 512,
        "seed": -1,
        "override_settings": {
            "sd_model_checkpoint": MODEL_CHECKPOINT
        }
    }

    try:
        response = requests.post(url, json=payload, timeout=300)
        res = response.json()
        return res["images"][0] if "images" in res else None
    except:
        return None


# -----------------------------------------------------
# 📥 Download Image
# -----------------------------------------------------
@app.route("/api/download/<int:image_id>")
def download(image_id):
    if image_id not in generated_images:
        return jsonify({"error": "Not found"}), 404
    
    img = base64.b64decode(generated_images[image_id]["base64"])
    file = BytesIO(img)
    return send_file(file, mimetype="image/png",
                     as_attachment=True,
                     download_name=f"floorplan_{image_id}.png")


# -----------------------------------------------------
# 🖼 Fetch generated image
# -----------------------------------------------------
@app.route("/api/image/<img_id>")
def get_image(img_id):
    data = generated_images.get(int(img_id))  # or str(img_id)

    if not data:
        return jsonify({"error": "Image not found"}), 404

    return jsonify({
        "base64": data["base64"],
        "prompt": data["prompt"],
        "enhanced_prompt": data["enhanced_prompt"],
        "params": data["params"]
    })

if __name__ == "__main__":
    print("Running Floor Plan Generator…")
    app.run(port=5000, debug=True)
