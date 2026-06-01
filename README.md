# YOLOv8 + Phi-3 Scene Understanding

An AI-powered image understanding system that combines YOLOv8 object detection with the Phi-3 Large Language Model (LLM) to generate natural language descriptions of images.

## Overview

This project uses YOLOv8 to detect objects in an image and then sends the detected object labels to a locally running Phi-3 model via Ollama. The LLM analyzes the detected objects and generates a human-readable description of the scene.

## Features

- Object Detection using YOLOv8
- Local LLM Integration using Phi-3
- Automatic Scene Description Generation
- Runs Completely Offline
- Saves Annotated Images with Bounding Boxes

## Tech Stack

- Python
- YOLOv8 (Ultralytics)
- OpenCV
- Ollama
- Phi-3 LLM

## Project Workflow

1. Load input image.
2. Detect objects using YOLOv8.
3. Extract object labels.
4. Send labels to Phi-3 through Ollama.
5. Generate a natural-language scene description.
6. Save image with detected bounding boxes.

## Example

### Input

Detected Objects:

```text
person
dog
bicycle
bench
```

### Generated Description

```text
A person is sitting on a bench in a park while interacting with a dog.
A bicycle is parked nearby, suggesting the person may be taking a break
during a ride. The scene appears peaceful and outdoors.
```

### Install Ollama

Download and install Ollama from:

https://ollama.com

Pull the Phi-3 model:

```bash
ollama pull phi3
```

## Run the Project

```bash
python detect.py
```

## Project Structure

```text
project/
│
├── detect.py
├── test.jpg
├── output.jpg
├── requirements.txt
├── README.md
└── yolov8n.pt
```

## Applications

- Image Captioning
- Smart Surveillance Systems
- Accessibility Tools
- AI Photo Organization
- Scene Understanding
- Computer Vision Research

## Future Enhancements

- Webcam Support
- Real-Time Video Analysis
- Streamlit Web Interface
- Support for Multiple LLMs
  - Phi-4
  - Qwen
  - Mistral
  - DeepSeek
- Voice-Based Scene Narration
- Vision-Language Model Integration
