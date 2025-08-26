# main.py
import uvicorn
import os
from src.utils.logging import logger
from src.app import app

def main():
    """Entry point for the application"""
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 3000))
    reload = os.getenv("RELOAD", "true").lower() == "true"
    log_level = os.getenv("LOG_LEVEL", "info")
    
    logger.info(f"Starting server on {host}:{port}")
    logger.info(f"Reload mode: {reload}")
    logger.info(f"Log level: {log_level}")
    logger.info(f"API Documentation available at: http://{host}:{port}/docs")
    logger.info(f"Alternative docs at: http://{host}:{port}/redoc")

    # Configure reload directories to exclude postgres data
    # Configure reload settings
    reload_dirs = None
    reload_excludes = None
    if reload:
        reload_dirs = ["/data/sql-agent-be/src"]  # Only watch src directory
        reload_excludes = [
            "/data/sql-agent-be/logs",
            "*.log",
            "logs/*",
            "__pycache__",
            "*.pyc"
        ]
    
    uvicorn.run(
        "src.app:app",
        host=host,
        port=port,
        reload=reload,
        reload_dirs=reload_dirs,
        reload_excludes=reload_excludes,
        log_level=log_level,
        access_log=True,
        server_header=False,
        date_header=False,
    )

if __name__ == "__main__":
    main()