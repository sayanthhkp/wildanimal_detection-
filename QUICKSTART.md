# 🚀 Quick Start Guide - 5 Minutes to Detection

## ⚡ Absolute Fastest Start

### Step 1: Install (30 seconds)
```bash
pip install ultralytics opencv-python torch transformers pygame
```

### Step 2: Test (1 minute)
```bash
cd d:\wildanimal
python myapp/test_detection.py
```

### Step 3: Try Detection (1 minute)
```python
from myapp.Aimodule import detect_all_threats, draw_detections
import cv2

# Load image
img = cv2.imread("your_image.jpg")

# Run detection
results = detect_all_threats(img)

# Show results
print(f"🐾 Animals: {len(results['animals'])}")
print(f"🔥 Fire: {len(results['fire'])}")
print(f"👤 Humans: {len(results['humans'])}")
```

---

## 🎯 Most Common Tasks

### Detect Animals
```python
from myapp.animal_detection import detect_animals_video
detect_animals_video(camera_id=0)  # Webcam
```

### Detect Fire
```python
from myapp.firedectio_detection import detect_fire_realtime
detect_fire_realtime(camera_id=0, play_sound=True)
```

### Detect Humans
```python
from myapp.Aimodule import detect_humans
import cv2

frame = cv2.imread("image.jpg")
humans = detect_humans(frame)
print(f"Humans: {len(humans)}")
```

### Process Video
```python
from myapp.detection_integration import WildlifeDetectionSystem

system = WildlifeDetectionSystem()
system.process_video("input.mp4", "output.mp4")
```

### Real-time Monitoring
```python
from myapp.Aimodule import run_live_detection
run_live_detection(camera_id=0)
```

---

## 📊 Check Results Format

All detections return:
```python
{
    "class": "tiger",        # What was detected
    "confidence": 0.95,      # How sure (0-1)
    "bbox": (x1, y1, x2, y2) # Where in image
}
```

---

## 🎮 Keyboard Controls

- **'q'** - Quit
- **'s'** - Save frame
- **Esc** - Emergency stop

---

## 📚 Full Docs

- 📖 [DETECTION_GUIDE.md](myapp/DETECTION_GUIDE.md) - Full reference
- ⚡ [QUICK_REFERENCE.txt](myapp/QUICK_REFERENCE.txt) - Quick lookup
- ✅ [SETUP_CHECKLIST.md](SETUP_CHECKLIST.md) - Setup help

---

## 🆘 Common Issues

| Problem | Solution |
|---------|----------|
| "ModuleNotFoundError" | `pip install ultralytics opencv-python` |
| No detections | Lower confidence: `conf_threshold=0.3` |
| Slow | Use frame_skip=30 or lower resolution |
| Audio not working | Check file exists: `D:\wildanimal\myapp\static\...mpeg` |

---

## ✅ What's Included

✅ Animal detection (50+ species)  
✅ Fire detection  
✅ Human detection  
✅ Real-time video processing  
✅ Webcam support  
✅ Django REST API  
✅ Full documentation  
✅ Test suite  
✅ Examples  

**You're all set! Start using the detection system now! 🎉**
