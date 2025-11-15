from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "project": "AutoParkPermit AutoSystem",
        "status": "Dev server LIVE",
        "drone": "DJI Mini 4 Pro",
        "controller": "DJI RC 2",
        "router": "TP-Link TL-WR1502X",
        "ai": "YOLOv8n + OpenALPR + Tesseract",
        "next": "ParkingNet + RTSP + Green/Red"
    }