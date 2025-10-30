# AutoSystem
Parking Drone Monitor uses DJI Mini 4 Pro to scan lots. Android app streams RTSP to FastAPI server. YOLOv8n detects cars → drone approaches → 48MP photo. OpenALPR reads plate; Tesseract OCR (color+logo ROI) fallback. SQLite checks valid/expired/stolen → Green/Red on dashboard. Local Wi-Fi, Dockerized, >95% accurate.
