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
A serene park comes into view where a person sits on an aged wooden bench, enjoying the crisp morning air and calm ambiance of nature. A playful dog bounds across the grass beside its owner who occasionally tosses frisbee to entertain their loyal pet. Nearby stands a bicycle with one wheel off-kilter; perhaps it is being repainfully fixed by someone wearing reflective safety gear, ensuring they're visible in this quiet hour of daylight reflection across the sunlit park pathways and foliage rustling lightly in the gentle wind.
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
