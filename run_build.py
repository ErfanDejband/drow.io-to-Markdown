# --- At the very top of your run_build.py ---
from dotenv import load_dotenv
# Load the environment variables from the .env file
import subprocess
import os
from google import genai
from google.genai import types
load_dotenv() 
# --- Configuration Constants ---

# DRAW.IO EXECUTABLE PATH
# The Draw.io CLI is the 'draw.io.exe' file inside this folder.
DRAWIO_CLI_DIR = 'draw.io-28.2.7-windows'
DRAWIO_EXECUTABLE = os.path.join(DRAWIO_CLI_DIR, 'draw.io.exe')

# INPUT DRAWIO FILE PATH (Source)
DRAWIO_SOURCE_DIR = os.environ.get('DRAWIO_SOURCE_DIR')
DRAWIO_FILENAME = os.environ.get('DRAWIO_FILENAME', 'MES - Database Schema.drawio')
DRAWIO_FILE_PATH = os.path.join(DRAWIO_SOURCE_DIR, DRAWIO_FILENAME)
PAGE_NAME = os.environ.get('PAGE_NAME', 'Database Schema')  # Default page name if not set

# OUTPUT FILE PATHS (Destination)
OUTPUT_DIR = os.getcwd()
OUTPUT_IMAGE_NAME = 'Database_Schema_Export.png'
OUTPUT_MARKDOWN_NAME = 'Database_Schema_Markdown.md'
OUTPUT_IMAGE_PATH = os.path.join(OUTPUT_DIR, OUTPUT_IMAGE_NAME)
OUTPUT_MARKDOWN_PATH = os.path.join(OUTPUT_DIR, OUTPUT_MARKDOWN_NAME)
# --------------------------------

def export_drawio_page():
    """Exports the specified Draw.io page as a PNG file."""
    print(f"Starting diagram export for '{DRAWIO_FILENAME}'...")

    # 1. Ensure the output directory exists
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 2. Construct the Draw.io CLI command
    try:
        export_command = [
            DRAWIO_EXECUTABLE, # Use the full path to the executable
            '-x', DRAWIO_FILE_PATH,
            '-o', OUTPUT_IMAGE_PATH,
            '-f', 'png',
            '--page', PAGE_NAME # Use the specific page name
        ]
        
        # Run the command
        subprocess.run(export_command, check=True, capture_output=True)
        print(f"✅ Export successful: {OUTPUT_IMAGE_PATH}")
        return True

    except subprocess.CalledProcessError as e:
        print(f"❌ Drawio CLI Error (Return Code {e.returncode}): Could not export file.")
        print(f"Stderr: {e.stderr.decode('utf-8')}")
        return False
    except FileNotFoundError:
        print(f"❌ Error: Draw.io executable not found at {DRAWIO_EXECUTABLE}")
        print("Please ensure the path is correct.")
        return False
    except Exception as e:
        print(f"An unexpected error occurred during export: {e}")
        return False
    
def generate_markdown_from_image():
    """Calls Gemini Vision API to create markdown from the exported image."""
    print("\n⏳ Calling Gemini Vision API to generate markdown...")
    
    # 1. Initialize Gemini Client
    try:
        # The client automatically looks for the GEMINI_API_KEY environment variable
        client = genai.Client()
    except Exception as e:
        print(f"❌ Gemini Client Error: Could not initialize client. Is GEMINI_API_KEY set?\nError: {e}")
        return

    # 2. Define the Prompt
    prompt = """
    You are an expert database schema documentation generator. Your task is to analyze the provided image,
    which contains a database schema diagram, and convert its structure into a clean, precise Markdown document.
    
    Your output **MUST** strictly adhere to the following format, which is provided as an example.

    **Rules to follow:**
    1.  **Structure:** The output must be organized by the main functional service groups, separated by a horizontal rule (`---`).
    2.  **Headings:** Use the table name as the level 3 heading (`###`). Use the database name as a 2 level heading (`##`).
    3.  **Tables:** Each table definition must be a Markdown table with three columns: `Column`, `Type`, and `Constraints`.
    4.  **Content:** Extract the column name, data type (including brackets like `[uuid]`, `str`, `int`), and all constraints (e.g., `PK`, `FK`, `[unique]`, `[indexed]`).
    5.  **Replicate Formatting:** Match the formatting of the example exactly, including the use of pipes (`|`) and dashes.

    --- EXAMPLE FORMAT TO FOLLOW ---
    ## MU_AUDIT_LOG
    ### audit_logs
    | Column | Type | Constraints |
    |--------|------|-------------|
    | id | [uuid] | PK |
    | table_name | str[indexed] | |
    | record_id | [uuid] | |
    | action_type | str[indexed] | |
    | msg_correlation_id[optional/indexed] | | |
    | operation_by_user_entity_id | int | FK |
    | old(jsonb) | | |
    | old_schema_id[indexed] | | |
    | created_at [datetime_UTC] | | |

    ### audit_changes
    | Column | Type | Constraints |
    |--------|------|-------------|
    | id | [uuid] | PK |
    | field_changed | str | |
    | old_value | int | |
    | new_value | int | |
    | fk_audit_log_id[uuid][indexed] | | FK |
    # ... (Include more of your example structure here, especially the service groupings)
    --- END OF EXAMPLE ---

    Now, generate the Markdown documentation for the database
    schema shown in the image below, strictly following the structure and rules provided in the example. Start immediately with the first table heading and Markdown table.
    """

    # 3. Load the Image for the API call (Using types.Part.from_bytes)
    try:
        with open(OUTPUT_IMAGE_PATH, 'rb') as image_file:
            image_bytes = image_file.read()

        image_part = types.Part.from_bytes(
            data=image_bytes,
            mime_type='image/png'
        )

        # 4. Call the API
        response = client.models.generate_content(
            model='gemini-2.5-flash', # Excellent model for multimodal tasks
            contents=[image_part, prompt]
        )

        # 5. Write the result to a markdown file
        markdown_content = response.text
        with open(OUTPUT_MARKDOWN_PATH, 'w', encoding='utf-8') as f:
            f.write(markdown_content)

        print(f"✅ Markdown generation successful! Output saved to: {OUTPUT_MARKDOWN_PATH}")

    except Exception as e:
        print(f"❌ Gemini API Error: {e}")
        print("Ensure you have a valid API key and the image file exists.")

def main():
    """Main function to run the complete automation cycle."""
    # export_drawio_page()
    if export_drawio_page():
        generate_markdown_from_image()
        print("\n✨ FULL AUTOMATION CYCLE COMPLETE.")

if __name__ == "__main__":
    main()