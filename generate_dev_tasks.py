import os
import time

tasks = [
    # BOX 5: SAAS (Infrastructure & Code)
    ("BOX5", "Create a Python Unit Test suite for the Risk Agent logic (Kelly Criterion)."),
    ("BOX5", "Write a script to verify 'dev_config.json' schema validation."),
    ("BOX5", "Create a 'requirements_checker.py' to verify all library versions."),
    ("BOX5", "Build a simple Flask API wrapper for the master ledger."),
    ("BOX5", "Write a clean-up script to archive old reports into a zip file."),

    # BOX 1: STOCKS (Financial Tools)
    ("BOX1", "Write a Python script to fetch S&P 500 tickers using yfinance."),
    ("BOX1", "Create a 'DCF Calculator' function in Python for valuation."),
    ("BOX1", "Write a script to detect 'Golden Cross' on moving averages."),

    # BOX 2: CRYPTO (Trading Bots)
    ("BOX2", "Create a CCXT script to check Binance API connectivity."),
    ("BOX2", "Write a Python function to calculate the 'Fear and Greed' index."),
    ("BOX2", "Build a simple 'Grid Trading' logic simulator in Python."),

    # BOX 3: YOUTUBE (Media Tools)
    ("BOX3", "Write a Python script using 'moviepy' to concatenate two video clips."),
    ("BOX3", "Create a script to generate a text-overlay on an image (Thumbnail)."),
    ("BOX3", "Write a function to extract keywords from a video transcript file."),

    # BOX 4: TIKTOK (Trend Tools)
    ("BOX4", "Write a script to simulate a 'Trend Score' based on hashtags."),
    ("BOX4", "Create a function to crop a 1920x1080 video into 9:16 vertical format."),
    ("BOX4", "Write a Python script to detect silence in audio files."),

    # BOX 6: FACEBOOK (Social Graph)
    ("BOX6", "Write a script to format a text post with hashtags automatically."),
    ("BOX6", "Create a simple schedule planner class in Python."),
    ("BOX6", "Write a function to analyze sentiment of a comment string.")
]

os.makedirs("start_tasks", exist_ok=True)

print(f"Generating {len(tasks)} tasks...")
for i, (box, prompt) in enumerate(tasks):
    filename = f"start_tasks/dev_task_{i+1:02d}_{box}.txt"
    content = f"[{box}] DEVELOPMENT TASK\nRequirement: {prompt}\nContext: The user wants to develop the project infrastructure. Use your coding skills."
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Created: {filename}")

print("Done. The Watcher will pick these up.")
