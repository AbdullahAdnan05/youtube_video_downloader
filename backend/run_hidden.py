from main import app
import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=5000,
        loop="asyncio",
        log_config=None  # 👈 disables default logging that uses sys.stderr
    )
