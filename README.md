# AI Video Analyzer

An automated pipeline that processes video content and converts visual information into structured textual metadata.

## Features

- Frame extraction using FFmpeg
- Scene detection using OpenCV
- AI caption generation
- Keyword extraction
- Metadata generation
- Video summary generation

## Pipeline

video
 ↓
frame extraction
 ↓
scene detection
 ↓
AI caption generation
 ↓
metadata
 ↓
video summary

## Project Structure

AI-Video-Analyzer
│
├── videos
├── frames
├── output
├── src
│   ├── extract_frames.py
│   ├── scene_detection.py
│   ├── caption_frames.py
│   ├── generate_metadata.py
│   └── generate_summary.py