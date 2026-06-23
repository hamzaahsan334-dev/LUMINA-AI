"""
Lumina AI - Main Entry Point
Application launcher with proper initialization.
"""
import uvicorn
import sys
from src.config import get_settings, ensure_directories
from src.utils.logger import setup_logging, get_logger


def main():
    """Main application entry point."""
    # Setup logging
    setup_logging()
    logger = get_logger(__name__)
    
    # Ensure required directories exist
    ensure_directories()
    
    # Get settings
    settings = get_settings()
    
    logger.info(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    logger.info(f"Environment: {'Development' if settings.DEBUG else 'Production'}")
    
    # Validate configuration
    if not settings.OPENAI_API_KEY and not settings.ANTHROPIC_API_KEY:
        logger.warning("No API keys configured. LLM operations will fail.")
    
    # Start server
    uvicorn.run(
        "src.api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower()
    )


if __name__ == "__main__":
    main()
