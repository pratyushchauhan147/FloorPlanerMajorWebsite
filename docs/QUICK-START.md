# Quick Start Guide - Floor Plan Generator

## ⚡ 30-Second Setup

### Prerequisites Check
```bash
# Check Python version
python --version  # Should be 3.8+

# Make sure Automatic1111 is running
curl http://localhost:7860/sdapi/v1/sd-models
```

### Installation
```bash
# 1. Extract/create project files (as provided)

# 2. Create virtual environment
python -m venv venv

# 3. Activate it
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run application
python app.py
```

### That's it!
Visit: **http://127.0.0.1:5000**

---

## 📁 File Structure

```
floor-plan-generator/
│
├── app.py                          # Main Flask application
│   ├── Routes: /, /api/generate, /api/download, /api/image
│   ├── Stable Diffusion API integration
│   └── Image management
│
├── requirements.txt                 # Python dependencies
│
├── utils/
│   ├── prompt_enhancer.py          # Prompt optimization
│   │   └── Adds architectural keywords & constraints
│   │
│   └── controlnet_processor.py      # ControlNet placeholder
│       └── Currently pass-through (ready for enhancement)
│
├── templates/
│   └── index.html                   # Complete UI (form + results)
│       ├── Form inputs
│       ├── Loading screen
│       ├── Results display
│       └── Error handling
│
├── static/
│   ├── style.css                    # Modern responsive styling
│   │   ├── Gradient backgrounds
│   │   ├── Loading animations
│   │   └── Mobile responsive
│   │
│   └── script.js                    # Frontend logic
│       ├── Form handling
│       ├── API communication
│       └── UI updates
│
└── README.md                        # Full documentation
```

---

## 🔄 Data Flow

```
┌─────────────────────────────────────────────────────────┐
│         USER ENTERS FLOOR PLAN REQUIREMENTS              │
│  (Prompt, Rooms, Bathrooms, Area, Balcony)              │
└────────────────────┬────────────────────────────────────┘
                     │
                     ↓
        ┌────────────────────────────┐
        │   FRONTEND VALIDATION      │
        │   (Client-side checks)     │
        └────────────────┬───────────┘
                         │
                         ↓
        ┌────────────────────────────────────┐
        │   API /api/generate POST REQUEST   │
        │   (JSON with form data)            │
        └────────────────┬───────────────────┘
                         │
                         ↓
        ┌────────────────────────────────────┐
        │   BACKEND VALIDATION & PARSING     │
        │   (Server-side checks)             │
        └────────────────┬───────────────────┘
                         │
                         ↓
        ┌──────────────────────────────────────────┐
        │  STEP 1: PROMPT ENHANCEMENT              │
        │  • Add architectural keywords            │
        │  • Calculate room sizes                  │
        │  • Add technical specifications          │
        │  • Format for Stable Diffusion           │
        └────────────────┬─────────────────────────┘
                         │
                         ↓
        ┌──────────────────────────────────────────────┐
        │  STEP 2: STABLE DIFFUSION GENERATION         │
        │  • Call Automatic1111 API                    │
        │  • POST /sdapi/v1/txt2img                    │
        │  • Wait for image generation (5-10 min)     │
        │  • Receive base64 encoded PNG image         │
        └────────────────┬─────────────────────────────┘
                         │
                         ↓
        ┌──────────────────────────────────────────┐
        │  STEP 3: CONTROLNET PROCESSING           │
        │  • Currently pass-through                │
        │  • Ready for edge detection/refinement   │
        └────────────────┬─────────────────────────┘
                         │
                         ↓
        ┌──────────────────────────────────────────┐
        │  STEP 4: STORE & RETURN                  │
        │  • Store image with metadata             │
        │  • Generate unique image ID              │
        │  • Return JSON response                  │
        └────────────────┬─────────────────────────┘
                         │
                         ↓
        ┌──────────────────────────────────────────┐
        │  FRONTEND DISPLAYS RESULTS               │
        │  • Hide loading screen                   │
        │  • Show generated image                  │
        │  • Display prompts & parameters          │
        │  • Show download button                  │
        └──────────────────────────────────────────┘
```

---

## 🎯 Key Features

### 1. Smart Prompt Enhancement
- Automatically adds architectural terminology
- Incorporates room specifications
- Ensures technical drawing style
- Optimizes for Stable Diffusion output

### 2. User-Friendly Interface
- Clean, modern design
- Real-time form validation
- Loading animation with status messages
- Responsive on all devices

### 3. Flexible Configuration
- Easy to change Automatic1111 URL
- Model switching support
- Customizable generation parameters
- ControlNet ready for enhancement

### 4. Result Management
- Base64 image display
- Download as PNG
- View enhanced prompt
- See generation parameters

---

## ⚙️ Generation Parameters

Default settings in `generate_with_stable_diffusion()`:

```python
{
    "prompt": "enhanced_prompt",
    "negative_prompt": "blurry, distorted, low quality, incorrect layout, messy",
    "steps": 30,                           # Quality (higher = slower)
    "cfg_scale": 7.5,                      # Guidance scale
    "width": 512,                          # Image width
    "height": 512,                         # Image height
    "sampler_index": "DPM++ 2M Karras",   # Sampler algorithm
    "seed": -1,                            # Random seed
    "override_settings": {
        "sd_model_checkpoint": MODEL_CHECKPOINT
    }
}
```

### Tuning Tips:
- **More details?** Increase steps (25→50)
- **Faster generation?** Decrease steps (30→15)
- **Stricter prompt adherence?** Increase cfg_scale (7.5→10)
- **More creative?** Decrease cfg_scale (7.5→5)

---

## 🔌 API Reference

### Generate Endpoint
```
POST /api/generate
Content-Type: application/json

Request:
{
  "prompt": "Modern minimalist apartment",
  "area": 1200,
  "rooms": 3,
  "bathrooms": 2,
  "balcony": "yes"
}

Response (Success):
{
  "status": "success",
  "image_id": 1234567890,
  "message": "Floor plan generated successfully"
}

Response (Error):
{
  "status": "error",
  "message": "Error description"
}
```

### Get Image Endpoint
```
GET /api/image/1234567890

Response:
{
  "image": "iVBORw0KGgoAAAANSUhEUgAAAA...",
  "prompt": "Original user prompt",
  "enhanced_prompt": "Enhanced architectural prompt...",
  "params": {
    "area": 1200,
    "rooms": 3,
    "bathrooms": 2,
    "balcony": true
  }
}
```

### Download Endpoint
```
GET /api/download/1234567890

Response: PNG image file (floorplan_1234567890.png)
```

---

## 🧪 Test Example

### Form Input:
- **Design**: "Cozy studio with kitchenette"
- **Area**: 500 sq ft
- **Rooms**: 1
- **Bathrooms**: 1
- **Balcony**: Yes

### Enhanced Prompt Generated:
```
Detailed floor plan: Cozy studio with kitchenette
1 bedrooms, 1 bathroom, with a balcony or outdoor space
Total area approximately 500 square feet

Technical specifications:
- Architectural floor plan drawing
- Top-down overhead view perspective
- Measurement labels and dimensions on walls
- Scale drawing with clear proportions
...
```

### Expected Result:
High-quality top-down view of floor plan with clear room layouts

---

## 🐛 Common Issues

| Issue | Solution |
|-------|----------|
| 404 - Page not found | Check URL is http://127.0.0.1:5000 |
| Connection refused | Ensure Flask is running |
| "Cannot connect to Automatic1111" | Check A1111 is running on port 7860 with --api flag |
| "Model not found" | Verify model name in app.py matches actual file |
| Generation timeout | Reduce steps parameter or increase timeout |
| Poor image quality | Improve prompt description or adjust CFG scale |

---

## 📊 Performance

| Aspect | Details |
|--------|---------|
| **Typical Generation Time** | 5-15 minutes (varies with steps) |
| **GPU Requirements** | 6GB+ VRAM recommended |
| **Supported Models** | Any Stable Diffusion safetensor models |
| **Image Size** | 512×512 (configurable) |
| **Max File Size** | 50MB (configurable) |

---

## 🚀 Next Steps

1. ✅ Set up Flask app (files provided)
2. ✅ Install dependencies (`pip install -r requirements.txt`)
3. ✅ Start Automatic1111 with API enabled
4. ✅ Run Flask: `python app.py`
5. ✅ Open browser: http://127.0.0.1:5000
6. ✅ Generate floor plans!

---

## 📞 Support Resources

- **Automatic1111 GitHub**: https://github.com/AUTOMATIC1111/stable-diffusion-webui
- **Stable Diffusion Docs**: https://huggingface.co/stabilityai
- **Flask Documentation**: https://flask.palletsprojects.com/
- **ControlNet**: https://github.com/lllyasviel/ControlNet

Happy generating! 🎨✨
