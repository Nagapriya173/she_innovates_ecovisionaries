# 🌍 EcoTrack AI  
### AI-Powered Smart Waste Classification & Sustainability Intelligence System

EcoTrack AI is an intelligent waste detection and sustainability analytics platform that uses Deep Learning to classify waste materials and estimate their environmental impact in real-time.

It combines computer vision, carbon footprint estimation, sustainability metrics, and an interactive analytics dashboard into one integrated system.

---

## 🚀 Key Features

### 🧠 AI Waste Classification
- EfficientNetB0 (CNN) pre-trained on ImageNet
- Transfer learning based classification
- Softmax probability confidence scoring
- Multi-object detection using 3×3 grid scanning strategy
- Duplicate filtering for clean output
- Confidence threshold filtering (> 60%)

### ♻ Waste Segregation Intelligence
- Automatic waste category mapping
- Smart bin color recommendation
- Impact severity classification (Low / Medium / High)
- Eco-friendly disposal suggestions

### 🌍 Sustainability Engine
- Carbon footprint estimation (kg CO₂e)
- Sustainability ratio calculation
- Waste diversion simulation
- Carbon savings estimation
- Recycling rate simulation
- Circular economy insights
- Methane impact awareness

### 📊 Analytics Dashboard
- Total scans tracking
- Total carbon emission tracking
- Sustainability ratio monitoring
- Dynamic carbon trend charts
- Category distribution charts
- Live sustainability progress bar
- Confusion matrix visualization

### 🎥 Dual Image Input
- Upload image option
- Live camera capture option
- Capture & analyze functionality

### 📡 Live Recycling Simulation
- Recycling rate estimation
- Waste diverted tracking
- Carbon saved tracking
- Sustainability progress indicator

### 🪐 Immersive UI
- Neon-themed futuristic dashboard
- 3D rotating Earth background (Three.js)
- Animated transitions
- Professional sidebar layout

---

# 🏗 System Architecture

```
User Input (Upload / Camera)
        ↓
FastAPI Backend
        ↓
Image Preprocessing (224x224 RGB)
        ↓
EfficientNetB0 CNN
        ↓
Softmax Prediction
        ↓
Grid-based Multi-Region Scanning
        ↓
Waste Mapping Logic
        ↓
Carbon Estimation Engine
        ↓
Frontend Dashboard Visualization
```

---

# 🧠 AI Model Details

### Model Used:
- EfficientNetB0
- Pre-trained on ImageNet
- Input Size: 224 × 224 RGB
- Global Average Pooling
- Dense Classification Head
- Softmax Output Layer

### Multi-Object Strategy:
Instead of YOLO bounding boxes, EcoTrack AI uses:
- 3×3 grid segmentation
- Region-wise prediction
- Confidence filtering (> 60%)
- Duplicate object removal
- Carbon aggregation across regions

### Confidence Interpretation:
- 90–100% → High Confidence
- 70–90% → Moderate Confidence
- <70% → Potential ambiguity

---

# 🌱 Carbon & Sustainability Logic

Each detected object is mapped to:

| Material | Estimated Carbon (kg CO₂e) |
|----------|----------------------------|
| Plastic  | ~6                         |
| Metal    | ~8                         |
| Glass    | ~4                         |
| Paper    | ~3                         |
| Organic  | ~2                         |
| Trash    | ~3                         |

### Severity Classification:
- Low Impact
- Medium Impact
- High Impact

### Sustainability Metrics Calculated:
- Sustainability Ratio
- Carbon Saved
- Waste Diverted
- Recycling Efficiency
- Impact Severity Level

---

# 🛠 Tech Stack

### Backend
- Python
- FastAPI
- TensorFlow / Keras
- EfficientNetB0
- Pillow
- NumPy

### Frontend
- HTML5
- CSS3 (Neon UI Theme)
- JavaScript
- Chart.js
- Three.js
- html2pdf.js

### Deployment Ready
- Dockerfile included
- CORS enabled
- REST API architecture

---

# ⚙ Installation & Setup

## 1️⃣ Clone Repository

```bash
git clone <your-repo-link>
cd she_innovates
```

---

## 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3️⃣ Run Backend

```bash
uvicorn main:app --reload
```

Backend runs at:
```
http://127.0.0.1:8000
```

---

## 4️⃣ Run Frontend

Open:
```
index.html
```

in your browser.

---

# 📡 API Endpoint

### POST /predict

Form-data:
```
file: image
```

Returns:
```
{
  detections: [],
  total_regions_detected: int,
  total_estimated_carbon: float
}
```

---

# 📊 Dashboard Capabilities

- Real-time carbon tracking
- Category distribution visualization
- Confusion matrix display
- Sustainability KPI monitoring
- Live recycling simulation
- Exportable PDF detection reports

---

# 🚀 Future Roadmap

- YOLOv8 real-time bounding box detection
- Object counting
- IoT Smart Bin Integration
- Municipal Waste API integration
- Carbon Credit Marketplace integration
- Edge deployment on Raspberry Pi
- Real sustainability dataset training
- Cloud dashboard hosting

---

# 🎯 Use Cases

- Smart cities
- Municipal waste management
- Educational sustainability awareness
- Environmental research dashboards
- Carbon monitoring prototypes
- AI-based recycling systems

---

# ⚠ Current Limitations

- Grid-based approximation (not bounding boxes)
- ImageNet-based object recognition mapping
- Carbon values are estimated lifecycle averages
- Not optimized for highly cluttered scenes

---

# 👩‍💻 Developed As

AI-powered sustainability intelligence prototype for smart environmental monitoring and waste management systems.

---

# 🌍 Vision

To build scalable AI-driven waste segregation and carbon intelligence systems that enable smarter cities and a greener planet.

---

# 📜 License

For academic, research, and demonstration purposes.

---
