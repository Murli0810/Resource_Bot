# Discord Visual Resource Analyzer Bot

A Discord bot that automatically detects YouTube and Instagram links, downloads the media, and uses the Gemini API to analyze the visuals. It extracts mentions of fonts, websites, and tools from the video, categorizes them, and replies directly in the Discord channel.

## Features
* **Auto-Detection:** Listens for `youtube.com`, `youtu.be`, and `instagram.com` links.
* **Media Downloading:** Uses `yt-dlp` to securely download videos to local storage.
* **AI Vision Analysis:** Uploads media to Google's Gemini API (Gemini 2.5 Flash) to identify and categorize text, tools, and websites visible in the video.
* **Auto-Cleanup:** Safely deletes downloaded media from the server after processing to save space.

## Prerequisites
Before running the bot, ensure you have the following installed:
* [Python 3.8+](https://www.python.org/downloads/)
* [FFmpeg](https://ffmpeg.org/download.html) (Required by `yt-dlp` for media processing)
* A Discord Bot Token (Get one from the [Discord Developer Portal](https://discord.com/developers/applications))
* A Gemini API Key (Get one from [Google AI Studio](https://aistudio.google.com/))

## Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/yourusername/your-repo-name.git](https://github.com/yourusername/your-repo-name.git)
    cd your-repo-name
    ```

2.  **Install required Python packages:**
    ```bash
    pip install discord.py yt-dlp google-genai
    ```

3.  **Set up your credentials:**
    * Open the main Python file and replace the placeholder variables with your actual API keys (or use a `.env` file if you prefer environment variables).
    * **Do not commit your keys to GitHub.**

4.  **Set up Instagram Authentication (Optional but recommended):**
    * Export your Instagram cookies using a browser extension (like "Get cookies.txt LOCALLY").
    * Save the file as `cookies.txt` in the root directory of the bot. This helps prevent download blocks from Instagram.

## Usage

1.  Start the bot:
    ```bash
    python bot.py
    ```
2.  Invite the bot to your Discord server.
3.  Send a message containing an Instagram or YouTube link.
4.  The bot will reply with a downloading status, process the video, and return a categorized list of extracted resources.

## Disclaimer
This project relies on web scraping and third-party APIs. Downloading media from platforms like YouTube and Instagram may be subject to their respective Terms of Service. Use responsibly and ensure your `yt-dlp` package is kept up to date.
