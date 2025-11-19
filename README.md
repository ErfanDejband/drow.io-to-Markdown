# ⚙️ Draw.io Schema Automation Tool

This tool automates the process of generating detailed Markdown documentation from a Draw.io database schema diagram using the Draw.io CLI and the Gemini API for visual analysis.

---

## 🎯 Prerequisites

Before running the script, ensure you have the following installed and set up:

1.  **Python 3.x:** (The script was developed and tested with Python 3.10+).
2.  **Draw.io CLI:**
    * The **draw.io-28.2.7-windows** available in your directory.
    * The script requires the path to the executable (`draw.io.exe`).
3.  **A Gemini API Key:**
    * You need a key from Google AI Studio.

---

## 🚀 Setup Guide

Follow these steps to set up the project locally.

### 1. Initial Setup

1.  **Clone the Repository:**
    ```bash
    git clone [YOUR_REPO_URL]
    cd [PROJECT_FOLDER]
    ```
2. **add drowio CLI**
    ``` 
    download Windows No Installer (zip) and unzip it in your workspace (https://github.com/jgraph/drawio-desktop/releases)
    ```

3.  **Create/Activate Virtual Environment:**
    ```bash
    python -m venv venv
    .\venv\Scripts\activate  # Windows
    # source venv/bin/activate # macOS/Linux
    ```

4.  **Install Python Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

### 2. Configure Environment Variables (`.env`)

Create a file named **`.env`** in the root directory of the project and add your Gemini API key:

```env
# .env file
# Replace "YOUR_ACTUAL_API_KEY_HERE" with your Gemini API Key
GEMINI_API_KEY="YOUR_ACTUAL_API_KEY_HERE"
```
## How to use
```
1- python run_build.py
or 
2- ctl+shift+B  (a shortcut to run this task)
