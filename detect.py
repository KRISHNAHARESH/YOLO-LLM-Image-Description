from ultralytics import YOLO
import cv2
import ollama

# Load YOLO
model = YOLO("yolov8n.pt")

# Read image
img = cv2.imread("test.jpg")

# Detect
results = model(img)

# Collect object names
objects = []

for box in results[0].boxes:
    cls = int(box.cls[0])
    label = model.names[cls]
    objects.append(label)

print("Detected:", objects)

# Send to LLM
prompt = f"""
Detected objects: {objects}

Describe what is happening in this scene in natural language.
"""

response = ollama.chat(
    model="phi3",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

print("AI Description:")
print(response["message"]["content"])

# Save image
results[0].save(filename="output.jpg")