# from fastapi import FastAPI, Request
# from fastapi.middleware.cors import CORSMiddleware
# import uvicorn
# import yt_dlp
# import os
# import sys
# import certifi

# # ✅ Dynamically resolve certifi CA path for PyInstaller builds
# if getattr(sys, 'frozen', False):
#     certifi_path = os.path.join(sys._MEIPASS, "certifi", "cacert.pem")
# else:
#     certifi_path = certifi.where()

# print("Certifi path used:", certifi_path)

# # ✅ Set CA bundle path for libraries like `requests`
# os.environ["REQUESTS_CA_BUNDLE"] = certifi_path

# app = FastAPI()

# # ✅ Allow CORS from your Chrome Extension
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],  # Restrict in production
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # ✅ Create download folder
# DOWNLOAD_DIR = os.path.join(os.path.expanduser("~"), "Downloads", "YTDownloader")
# os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# @app.post("/download")
# async def download_video(request: Request):
#     data = await request.json()
#     url = data["url"]

#     ydl_opts = {
#         "outtmpl": os.path.join(DOWNLOAD_DIR, "%(title)s.%(ext)s"),
#         "format": "best",
#     }

#     with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#         info = ydl.extract_info(url, download=True)

#     return {"status": "ok", "title": info["title"]}

# if __name__ == "__main__":
#     from main import app
#     uvicorn.run(app, host="127.0.0.1", port=5000, loop="asyncio")


import os
import sys
import certifi
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import yt_dlp

# Dynamically resolve certifi CA path for PyInstaller builds
if getattr(sys, "frozen", False):
    certifi_path = os.path.join(sys._MEIPASS, "certifi", "cacert.pem")
else:
    certifi_path = certifi.where()

print("Certifi path used:", certifi_path)
os.environ["REQUESTS_CA_BUNDLE"] = certifi_path

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DOWNLOAD_DIR = os.path.join(os.path.expanduser("~"), "Downloads", "YTDownloader")
os.makedirs(DOWNLOAD_DIR, exist_ok=True)


@app.post("/download")
def download_video(request_data: dict):
    url = request_data.get("url")
    if not url:
        return JSONResponse(
            status_code=400,
            content={"status": "error", "detail": "Missing 'url' in request body"},
        )
    ydl_opts = {
            "outtmpl": os.path.join(DOWNLOAD_DIR, "%(title)s.%(ext)s"),
            "format": "bv*+ba/b",
            "merge_output_format": "mp4",
            "nocolor": True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
        return {"status": "ok", "title": info.get("title", "Unknown Title")}
    except Exception as e:
        print("Download error:", repr(e))
        return JSONResponse(
            status_code=500,
            content={"status": "error", "detail": str(e)},
        )


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=5000)