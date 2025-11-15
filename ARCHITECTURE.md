# Floor Plan Generator - System Architecture & Diagrams

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER BROWSER                            │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │              Flask Web Application (Port 5000)             │ │
│  │                                                             │ │
│  │  ┌──────────────────────────────────────────────────────┐  │ │
│  │  │         Form Input (HTML/CSS/JavaScript)             │  │ │
│  │  │  • Design Description (textarea)                      │  │ │
│  │  │  • Area of Field (number input)                       │  │ │
│  │  │  • Number of Rooms (number input)                     │  │ │
│  │  │  • Number of Bathrooms (number input)                 │  │ │
│  │  │  • Balcony Preference (checkbox)                      │  │ │
│  │  └──────────────────────────────────────────────────────┘  │ │
│  │                          ↓                                  │ │
│  │  ┌──────────────────────────────────────────────────────┐  │ │
│  │  │           Loading Screen with Animation              │  │ │
│  │  │  • Spinner animation                                  │  │ │
│  │  │  • Status messages                                    │  │ │
│  │  │  • Estimated time                                     │  │ │
│  │  └──────────────────────────────────────────────────────┘  │ │
│  │                          ↓                                  │ │
│  │  ┌──────────────────────────────────────────────────────┐  │ │
│  │  │           Results Display                             │  │ │
│  │  │  • Generated Image (base64 PNG)                        │  │ │
│  │  │  • Original Prompt                                     │  │ │
│  │  │  • Enhanced Prompt Used                                │  │ │
│  │  │  • Generation Parameters                               │  │ │
│  │  │  • Download Button                                     │  │ │
│  │  │  • Generate Another Button                             │  │ │
│  │  └──────────────────────────────────────────────────────┘  │ │
│  └────────────────────────────────────────────────────────────┘ │
└──────────────────────────────┬──────────────────────────────────┘
                               │ AJAX / JSON
                               ↓
┌──────────────────────────────────────────────────────────────────┐
│                    FLASK BACKEND (Python)                        │
│                                                                  │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │                    Route: /                                │ │
│  │              Returns main HTML template                    │ │
│  └────────────────────────────────────────────────────────────┘ │
│                                                                  │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │           Route: POST /api/generate                        │ │
│  │                                                             │ │
│  │  [1] Input Validation                                      │ │
│  │      ├─ Check prompt length (min 5 chars)                  │ │
│  │      ├─ Validate room count (min 1)                        │ │
│  │      ├─ Validate area (min 100 sq ft)                      │ │
│  │      └─ Return error if validation fails                   │ │
│  │                                                             │ │
│  │  [2] Prompt Enhancement (PromptEnhancer class)             │ │
│  │      ├─ Inject architectural keywords                      │ │
│  │      ├─ Add room specifications                             │ │
│  │      ├─ Include technical drawing requirements              │ │
│  │      └─ Generate detailed enhanced prompt                   │ │
│  │                                                             │ │
│  │  [3] API Call to Automatic1111                             │ │
│  │      ├─ POST to http://localhost:7860/sdapi/v1/txt2img     │ │
│  │      ├─ Send enhanced prompt                                │ │
│  │      ├─ Specify model checkpoint                            │ │
│  │      ├─ Set generation parameters                           │ │
│  │      ├─ Wait for response (5-15 minutes)                    │ │
│  │      └─ Extract base64 image                                │ │
│  │                                                             │ │
│  │  [4] ControlNet Processing (ControlNetProcessor class)     │ │
│  │      ├─ Currently: pass-through                             │ │
│  │      ├─ Future: Edge detection / refinement                 │ │
│  │      └─ Return processed image                              │ │
│  │                                                             │ │
│  │  [5] Store & Return                                         │ │
│  │      ├─ Store image in memory dict                          │ │
│  │      ├─ Generate unique image ID (timestamp)                │ │
│  │      ├─ Return success response with image_id               │ │
│  │      └─ Image metadata stored for retrieval                 │ │
│  │                                                             │ │
│  └────────────────────────────────────────────────────────────┘ │
│                                                                  │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │           Route: GET /api/image/<image_id>                 │ │
│  │          Returns image details as JSON                     │ │
│  └────────────────────────────────────────────────────────────┘ │
│                                                                  │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │        Route: GET /api/download/<image_id>                 │ │
│  │      Returns PNG image as file download                    │ │
│  └────────────────────────────────────────────────────────────┘ │
│                                                                  │
└──────────────────────────────┬──────────────────────────────────┘
                               │ HTTP REST API
                               ↓
┌──────────────────────────────────────────────────────────────────┐
│              AUTOMATIC1111 WEBUI (External Service)              │
│                                                                  │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │         Stable Diffusion Model (GPU)                       │ │
│  │                                                             │ │
│  │  • Model: floor_plan_model.safetensors                      │ │
│  │  • Input: Enhanced text prompt                              │ │
│  │  • Process: Diffusion sampling (30 steps)                   │ │
│  │  • Output: Generated floor plan image (base64)              │ │
│  │                                                             │ │
│  └────────────────────────────────────────────────────────────┘ │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

---

## 📊 Data Flow Diagram

```
USER INPUTS
    │
    ├─ Prompt: "Modern apartment layout"
    ├─ Area: 1200 sq ft
    ├─ Rooms: 3
    ├─ Bathrooms: 2
    └─ Balcony: Yes
    │
    ↓
VALIDATION LAYER
    │
    ├─ Prompt length? ✓
    ├─ Area >= 100? ✓
    ├─ Rooms >= 1? ✓
    └─ Bathrooms >= 0? ✓
    │
    ↓
PROMPT ENHANCEMENT
    │
    Input: "Modern apartment layout"
    │
    Enhancement Process:
    ├─ Add room description: "3 bedrooms, 2 bathrooms, with balcony"
    ├─ Add area info: "Total area ~1200 sq ft"
    ├─ Add technical specs: "architectural drawing, top-down view"
    ├─ Add style keywords: "minimalist design, modern aesthetic"
    └─ Add quality descriptors: "professional blueprint, clean lines"
    │
    Output: Enhanced architectural prompt (500+ chars)
    │
    ↓
STABLE DIFFUSION API CALL
    │
    Request Body: {
        "prompt": "Detailed floor plan: Modern apartment layout...",
        "negative_prompt": "blurry, distorted, low quality...",
        "steps": 30,
        "cfg_scale": 7.5,
        "sampler_index": "DPM++ 2M Karras",
        "sd_model_checkpoint": "floor_plan_model.safetensors"
    }
    │
    ↓
IMAGE GENERATION (Automatic1111)
    │
    Process: (5-15 minutes depending on GPU)
    ├─ Load model to GPU
    ├─ Tokenize prompt (CLIP)
    ├─ Encode to latent space
    ├─ Run diffusion (30 steps)
    ├─ Decode from latent space
    └─ Output: 512x512 PNG image
    │
    ↓
RESPONSE: Base64 encoded image
    │
    ↓
CONTROLNET PROCESSING
    │
    Current: Pass-through (image returned as-is)
    Future: Edge detection + refinement
    │
    ↓
STORAGE
    │
    Image stored with metadata:
    ├─ Unique ID (timestamp)
    ├─ Original prompt
    ├─ Enhanced prompt
    ├─ Generation parameters
    └─ Image base64 data
    │
    ↓
RETURN TO USER
    │
    Response: {
        "status": "success",
        "image_id": 1234567890,
        "message": "Floor plan generated successfully"
    }
    │
    ↓
FRONTEND DISPLAY
    │
    ├─ Hide loading screen
    ├─ Show generated image
    ├─ Display prompts
    ├─ Show parameters
    ├─ Enable download button
    └─ Offer to generate another
```

---

## 🔗 Component Interactions

```
┌────────────────────────────────────────────────────────────┐
│                   Main Application (app.py)                │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Flask Application Instance                          │  │
│  │  • Debug mode: True                                  │  │
│  │  • Port: 5000                                        │  │
│  │  • Max upload: 50MB                                  │  │
│  └──────────────────────────────────────────────────────┘  │
│                          ↓                                  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Route Handlers                                      │  │
│  │                                                       │  │
│  │  @app.route('/')                                     │  │
│  │  └─→ index() → render_template('index.html')         │  │
│  │                                                       │  │
│  │  @app.route('/api/generate', methods=['POST'])       │  │
│  │  └─→ generate()                                      │  │
│  │      ├─→ Validate input                              │  │
│  │      ├─→ Call prompt_enhancer.enhance()              │  │
│  │      ├─→ Call generate_with_stable_diffusion()       │  │
│  │      ├─→ Call controlnet_processor.process()         │  │
│  │      └─→ Return JSON response                        │  │
│  │                                                       │  │
│  │  @app.route('/api/image/<image_id>')                 │  │
│  │  └─→ get_image() → Return image data as JSON         │  │
│  │                                                       │  │
│  │  @app.route('/api/download/<image_id>')              │  │
│  │  └─→ download_image() → Send file as attachment      │  │
│  │                                                       │  │
│  └──────────────────────────────────────────────────────┘  │
│                          ↓                                  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Support Functions                                  │  │
│  │                                                       │  │
│  │  generate_with_stable_diffusion(prompt)              │  │
│  │  ├─ Build payload dictionary                         │  │
│  │  ├─ POST to Automatic1111 API                        │  │
│  │  ├─ Handle response                                  │  │
│  │  ├─ Extract base64 image                             │  │
│  │  └─ Return image data or None                        │  │
│  │                                                       │  │
│  └──────────────────────────────────────────────────────┘  │
│                          ↓                                  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Utility Classes                                     │  │
│  │                                                       │  │
│  │  PromptEnhancer (from utils/prompt_enhancer.py)      │  │
│  │  ├─ __init__()                                       │  │
│  │  │  └─ Initialize keyword lists                      │  │
│  │  └─ enhance(prompt, rooms, ..., area)                │  │
│  │     └─ Return enhanced prompt string                 │  │
│  │                                                       │  │
│  │  ControlNetProcessor (from utils/controlnet_processor.py) │
│  │  ├─ __init__()                                       │  │
│  │  ├─ process(image_base64)                            │  │
│  │  ├─ enable_controlnet(model_name)                    │  │
│  │  └─ disable_controlnet()                             │  │
│  │                                                       │  │
│  └──────────────────────────────────────────────────────┘  │
│                          ↓                                  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Global State                                        │  │
│  │                                                       │  │
│  │  Configuration:                                       │  │
│  │  ├─ AUTOMATIC1111_API_URL = "http://localhost:7860" │  │
│  │  └─ MODEL_CHECKPOINT = "floor_plan_model.safetensors" │  │
│  │                                                       │  │
│  │  Storage:                                             │  │
│  │  └─ generated_images = {} (in-memory dict)           │  │
│  │     └─ Key: image_id (timestamp)                     │  │
│  │     └─ Value: {base64, prompt, params...}            │  │
│  │                                                       │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                             │
└────────────────────────────────────────────────────────────┘
```

---

## 🎨 Frontend Architecture

```
┌─────────────────────────────────────────────────┐
│         index.html (Complete Single Page)       │
│                                                  │
│  <DOCTYPE html>                                  │
│  ├─ <head>                                       │
│  │  ├─ Meta tags (charset, viewport)             │
│  │  ├─ Title: "Floor Plan Generator"             │
│  │  └─ Link: style.css                           │
│  │                                               │
│  ├─ <body>                                       │
│  │  ├─ <header class="header">                   │
│  │  │  ├─ <h1>🏗️ Floor Plan Generator</h1>       │
│  │  │  └─ <p>Subtitle</p>                        │
│  │  │                                            │
│  │  ├─ <main class="main-content">               │
│  │  │  ├─ <section class="form-section">         │
│  │  │  │  └─ <form id="floorPlanForm">           │
│  │  │  │     ├─ Prompt textarea                   │
│  │  │  │     ├─ Area input                        │
│  │  │  │     ├─ Rooms input                       │
│  │  │  │     ├─ Bathrooms input                   │
│  │  │  │     ├─ Balcony checkbox                  │
│  │  │  │     └─ Generate button                   │
│  │  │  │                                          │
│  │  │  └─ <section class="results-section">      │
│  │  │     ├─ <div class="loading-screen">        │
│  │  │     │  ├─ Spinner animation                │
│  │  │     │  └─ Loading messages                 │
│  │  │     │                                       │
│  │  │     ├─ <div class="results-display">       │
│  │  │     │  ├─ Image container                  │
│  │  │     │  ├─ Prompt details                   │
│  │  │     │  ├─ Parameters list                  │
│  │  │     │  └─ Action buttons (Download, Retry) │
│  │  │     │                                       │
│  │  │     └─ <div class="error-display">         │
│  │  │        ├─ Error icon                       │
│  │  │        ├─ Error message                    │
│  │  │        └─ Retry button                     │
│  │  │                                            │
│  │  └─ <footer class="footer">                   │
│  │     └─ Attribution & info                     │
│  │                                               │
│  └─ <script src="script.js"></script>            │
│                                                  │
└─────────────────────────────────────────────────┘
       │
       ├─ Styled by: style.css (400+ lines)
       │  ├─ Gradient backgrounds
       │  ├─ Form styling
       │  ├─ Loading animations
       │  ├─ Result displays
       │  └─ Responsive grid/flex layouts
       │
       └─ Powered by: script.js (200+ lines)
          ├─ Form submission handler
          ├─ Validation logic
          ├─ API communication (fetch)
          ├─ UI state management
          └─ Error handling
```

---

## 🔄 Request/Response Cycle

```
CLIENT SIDE (Browser)                          SERVER SIDE (Flask)
════════════════════════════════════════════════════════════════════

1. User fills form
   │
   └─→ Click "Generate"
       │
       ├─ Validate form fields
       └─ If valid, continue
           │
           ↓ AJAX POST Request
           └─→ /api/generate
               Headers: Content-Type: application/json
               Body: {
                   "prompt": "...",
                   "area": 1200,
                   "rooms": 3,
                   "bathrooms": 2,
                   "balcony": "yes"
               }
                                                │
                                                ↓
                                    @app.route('/api/generate')
                                    def generate():
                                        │
                                        ├─ Parse JSON request
                                        │
                                        ├─ Validate inputs
                                        │  └─ If invalid, return error
                                        │
                                        ├─ Enhance prompt
                                        │
                                        ├─ Call Stable Diffusion
                                        │  └─ Wait 5-15 min
                                        │
                                        ├─ Process with ControlNet
                                        │
                                        ├─ Store image
                                        │
                                        └─ Return JSON:
                                           {
                                             "status": "success",
                                             "image_id": 1234567890
                                           }
                                                │
2. Show loading screen    ←─────────────────────┤
   (spinner + status)                           │
                                                │
3. Poll for results       ──────────────────────┘
   │
   └─→ GET /api/image/<image_id>
       │
       ↓ Response: {
           "image": "iVBORw0KGgo...",
           "prompt": "...",
           "enhanced_prompt": "...",
           "params": {...}
       }
       │
       ├─ Hide loading
       ├─ Display image
       ├─ Show prompts & params
       └─ Enable download button
           │
           ↓ User clicks download
           │
           └─→ GET /api/download/<image_id>
               │
               ↓ File saved to Downloads
```

---

## 💾 Data Storage

```
In-Memory Storage (Python Dictionary):

generated_images = {
    1234567890: {
        'base64': 'iVBORw0KGgoAAAANSUhEUgAAAA...',
        'prompt': 'Modern minimalist apartment',
        'enhanced_prompt': 'Detailed floor plan: Modern minimalist...',
        'params': {
            'area': 1200,
            'rooms': 3,
            'bathrooms': 2,
            'balcony': True
        }
    },
    1234567891: {
        'base64': '...',
        'prompt': '...',
        'enhanced_prompt': '...',
        'params': {...}
    },
    ...
}

Key: timestamp (image_id)
Value: Dictionary with:
  - base64: PNG image encoded as base64 string
  - prompt: User's original prompt
  - enhanced_prompt: Enhanced prompt used for generation
  - params: User parameters (area, rooms, bathrooms, balcony)

Lifecycle:
├─ Created: When image generated (POST /api/generate)
├─ Stored: In memory while Flask running
├─ Retrieved: Via GET /api/image/<image_id>
├─ Downloaded: Via GET /api/download/<image_id>
└─ Cleared: When Flask restarts (not persistent)

Future: Replace with database (SQLite, PostgreSQL, etc.)
```

---

## 🚀 Deployment Architecture

```
Local Development:
    Browser (http://127.0.0.1:5000)
         ↓
    Flask (python app.py)
         ↓
    Automatic1111 (http://localhost:7860)

Production (Docker):
    Browser (http://your-domain.com)
         ↓
    Nginx/Gunicorn
         ↓
    Flask Container
         ↓
    Automatic1111 Container

Production (Cloud):
    Browser (http://your-app.cloud.com)
         ↓
    Load Balancer
         ↓
    Multiple Flask Instances
         ↓
    Stable Diffusion Service
    (or external API)
```

---

This comprehensive architecture ensures:
- Clear separation of concerns
- Easy to understand data flow
- Simple to extend and modify
- Production-ready structure
- Scalable design
