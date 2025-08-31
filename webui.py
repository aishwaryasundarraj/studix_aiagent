from dotenv import load_dotenv
load_dotenv()

import argparse
import os
import subprocess
import sys
from src.webui.interface import theme_map, create_ui

def ensure_playwright_browsers():
    """Install Playwright and Chromium if not already installed."""
    try:
        import playwright  # noqa
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "playwright"])

    # Install Chromium (headless) if not installed
    subprocess.check_call([sys.executable, "-m", "playwright", "install", "chromium"])

def main():
    parser = argparse.ArgumentParser(description="Gradio WebUI for Browser Agent")
    parser.add_argument(
        "--ip",
        type=str,
        default="0.0.0.0",  # Listen on all interfaces
        help="IP address to bind to"
    )
    parser.add_argument(
        "--port",
        type=int,
        default=int(os.environ.get("PORT", 7788)),  # Use cloud-assigned port if available
        help="Port to listen on"
    )
    parser.add_argument(
        "--theme",
        type=str,
        default="Ocean",
        choices=theme_map.keys(),
        help="Theme to use for the UI"
    )
    args = parser.parse_args()

    # Ensure Playwright and browsers are ready
    ensure_playwright_browsers()

    # Create UI
    demo = create_ui(theme_name=args.theme)

    # Launch server
    demo.queue().launch(
        server_name=args.ip,
        server_port=args.port,
        share=False  # Set True if you want Gradio to generate a public link
    )

if __name__ == '__main__':
    main()
