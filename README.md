# Floor Plan Generator - Setup & Usage Guide

## 📋 Project Overview

A Flask web application that generates professional floor plans using AI-powered Stable Diffusion. The system takes user input (design description, room count, area, etc.) and converts it into optimized prompts for generating floor plans with a fine-tuned Stable Diffusion model.

### Workflow:
1. User enters design description + floor plan specifications
2. Prompt gets enhanced with architectural keywords and constraints
3. Stable Diffusion generates floor plan image via Automatic1111 API
4. ControlNet processes the image (currently pass-through, ready for enhancement)
5. Results displayed with download option

---

## 🚀 Installation & Setup

### Step 1: Prerequisites
- **Python 3.8+** installed
- **Automatic1111 WebUI** running on `http://localhost:7860`
- **Fine-tuned model** loaded: `floor_plan_model.safetensors`

### Step 2: Clone/Create Project Structure

```
floor-plan-generator/
├── app.py
├── requirements.txt
├── templates/
│   ├── index.html
│   ├── loading.html
│   └── results.html
├── static/
│   ├── style.css
│   └── script.js
├── utils/
│   ├── prompt_enhancer.py
│   └── controlnet_processor.py
└── README.md
```

### Step 3: Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### Step 4: Verify Automatic1111 Setup

Make sure your Automatic1111 instance is running:

```bash
# In your Automatic1111 directory
python webui.py --listen 127.0.0.1 --port 7860 --api
```

Verify the API is accessible:
```bash
curl http://localhost:7860/sdapi/v1/sd-models
```

### Step 5: Update Configuration (Optional)

Edit `app.py` to change:
- `AUTOMATIC1111_API_URL`: Change if not on localhost:7860
- `MODEL_CHECKPOINT`: Update if model name is different

```python
AUTOMATIC1111_API_URL = "http://localhost:7860"  # Change if needed
MODEL_CHECKPOINT = "floor_plan_model.safetensors"  # Your model name
```

---

## 🏃 Running the Application

```bash
# Make sure virtual environment is activated
python app.py
```

The application will start at: **http://127.0.0.1:5000**

---

## 📝 User Interface

### Form Fields:

1. **Design Description** (required)
   - Describe the style and layout you want
   - Example: "Modern minimalist apartment with open living area"

2. **Total Area** (required)
   - Size in square feet
   - Minimum: 100 sq ft
   - Default: 1000 sq ft

3. **Number of Rooms** (required)
   - Number of bedrooms/main rooms
   - Default: 3

4. **Number of Bathrooms** (required)
   - Number of bathrooms
   - Default: 1

5. **Include Balcony/Outdoor Space** (optional)
   - Checkbox to add outdoor areas

### Buttons:

- **Generate Floor Plan**: Start generation
- **Download Floor Plan**: Save generated image
- **Generate Another**: Start over

---

## 🔧 API Endpoints

### 1. Generate Floor Plan
```
POST /api/generate
Content-Type: application/json

{
  "prompt": "Modern apartment layout",
  "area": 1200,
  "rooms": 3,
  "bathrooms": 2,
  "balcony": "yes"
}

Response:
{
  "status": "success",
  "image_id": 1234567890,
  "message": "Floor plan generated successfully"
}
```

### 2. Get Image Details
```
GET /api/image/<image_id>

Response:
{
  "image": "base64_encoded_image",
  "prompt": "original prompt",
  "enhanced_prompt": "enhanced prompt with architectural keywords",
  "params": {
    "area": 1000,
    "rooms": 3,
    "bathrooms": 2,
    "balcony": true
  }
}
```

### 3. Download Image
```
GET /api/download/<image_id>

Returns: PNG image file
```

---

## 🧠 Prompt Enhancement System

The system automatically enhances user prompts with:

1. **Architectural Keywords**: "architectural drawing", "top-down view", "floor plan", "blueprint"
2. **Technical Specifications**: Measurement labels, scale drawing, dimensions
3. **Layout Keywords**: "logical flow", "efficient layout", "functional spaces"
4. **Style Keywords**: "minimalist design", "modern aesthetic"

Example Enhancement:
```
User Prompt: "Simple 3 bedroom home"

Enhanced Prompt:
Detailed floor plan: Simple 3 bedroom home
3 bedrooms, 2 bathrooms
Total area approximately 1500 square feet
Average room size approximately 200 sq ft

Technical specifications:
- Architectural floor plan drawing
- Top-down overhead view perspective
- Measurement labels and dimensions on walls
- Scale drawing with clear proportions
- Professional blueprint style
...
```

---

## 🎨 Customization

### Modify Prompt Enhancement

Edit `utils/prompt_enhancer.py`:
```python
class PromptEnhancer:
    def __init__(self):
        self.architectural_keywords = [
            # Add your keywords here
        ]
```

### Adjust Generation Parameters

Edit `app.py` in `generate_with_stable_diffusion()`:
```python
payload = {
    "steps": 30,           # Higher = better quality, slower
    "cfg_scale": 7.5,      # Guidance scale
    "sampler_index": "DPM++ 2M Karras",  # Sampler method
    "width": 512,
    "height": 512,
    # ... other parameters
}
```

### Recommended Settings for Floor Plans:
- **Steps**: 25-50 (higher for better quality)
- **CFG Scale**: 7-10 (higher for stricter prompt adherence)
- **Sampler**: "DPM++ 2M Karras" or "Euler"
- **Seed**: -1 (random) for variety

---

## 🤖 Future ControlNet Integration

The `utils/controlnet_processor.py` is a placeholder for ControlNet integration.

To enable ControlNet:

1. Install ControlNet extension in Automatic1111
2. Update `controlnet_processor.py`:

```python
def process(self, image_base64):
    # Implement ControlNet API call
    # Example: Use Canny edge detection
    url = f"{self.controlnet_api_url}/sdapi/v1/txt2img"
    # ... make API call with controlnet parameters
    return processed_image_base64
```

3. Enable in `app.py`:
```python
controlnet_processor.enable_controlnet("control_canny_edge")
```

---

## 🐛 Troubleshooting

### Issue: "Cannot connect to Automatic1111"
- Verify Automatic1111 is running on the correct port
- Check firewall settings
- Ensure `--api` flag is enabled when starting Automatic1111

### Issue: "Model not found"
- Verify model file name in `app.py`
- Check model is in: `stable-diffusion-webui/models/Stable-diffusion/`

### Issue: Long generation times
- Reduce `steps` parameter in `app.py`
- Use a faster sampler (e.g., "Euler")
- Reduce image dimensions (512x512 is standard)

### Issue: Poor floor plan quality
- Improve user prompt description
- Adjust CFG scale (7.5-10 works best for structured layouts)
- Fine-tune model specifically for floor plans
- Add ControlNet for structural constraints

---

## 📊 Performance Tips

1. **GPU Memory**: 6GB+ VRAM recommended
2. **Image Size**: 512x512 is standard (good balance)
3. **Steps**: 30 steps gives good results (5-10 min generation)
4. **Batch Processing**: Currently single image, modify for batch if needed

---

## 📚 Additional Resources

- Automatic1111 Documentation: https://github.com/AUTOMATIC1111/stable-diffusion-webui
- Stable Diffusion: https://huggingface.co/stabilityai/stable-diffusion
- ControlNet: https://github.com/lllyasviel/ControlNet
- Flask Documentation: https://flask.palletsprojects.com/

---

## 📄 License

This project uses open-source components. Refer to individual licenses for Stable Diffusion, Automatic1111, and Flask.

---

## 💡 Tips for Best Results

1. **Detailed Prompts**: Describe style, layout, and any specific requirements
2. **Realistic Areas**: Use realistic square footage for space calculations
3. **Room Count**: Match rooms to area size
4. **Architectural Style**: Include style preference (modern, minimalist, traditional)
5. **Multiple Generations**: Try different prompts and parameters for variations

Example Good Prompts:
- "Minimalist studio apartment with combined living and sleeping area, modern kitchen"
- "Contemporary 2-bedroom condo with open concept living, sleek modern design"
- "Family home with separated rooms, cozy traditional style, efficient layout"

---

## 🤝 Support & Contributions

For issues or improvements, please refer to the project documentation.

Happy floor plan generating! 🏗️✨
