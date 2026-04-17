"""Use Gemini Flash 3 to generate a Chrome Dark Mode Toggle plugin."""

import json
import os
from google import genai

client = genai.Client(api_key="AQ.Ab8RN6JHFXsWTazmNUA4lYkFZcaw4iWZo7n5mY8HipPRla5crQ")

PROMPT = """
Generate a complete Chrome Extension (Manifest V3) called "Dark Mode Toggle" that injects CSS to flip any website to dark mode.

Return ONLY a valid JSON object (no markdown, no code fences) with these exact keys, each containing the full file content as a string:

{
  "manifest.json": "<content>",
  "popup.html": "<content>",
  "popup.js": "<content>",
  "content.js": "<content>",
  "dark-mode.css": "<content>",
  "background.js": "<content>"
}

Requirements:
1. manifest.json: Manifest V3, permissions for activeTab, storage, scripting. content_scripts should NOT be declared in manifest — injection is done programmatically.
2. popup.html: A small popup with a toggle switch (styled nicely) showing On/Off state.
3. popup.js: Reads toggle state from chrome.storage, updates UI, and sends message to background to inject/remove CSS on the active tab. Persists state per-tab or globally.
4. background.js: Listens for messages from popup. Uses chrome.scripting.insertCSS / removeCSS to inject or remove dark-mode.css on the active tab.
5. content.js: (can be minimal or empty — logic is in background.js)
6. dark-mode.css: Comprehensive dark mode CSS that:
   - Inverts colors using filter: invert(1) hue-rotate(180deg) on html
   - Re-inverts images, videos, canvas, svg so they look normal
   - Sets background-color: #1a1a2e on body as fallback
   - Handles common elements (inputs, buttons, code blocks)
   - Uses !important to override site styles

Make the toggle switch look modern with a sliding animation (CSS only, inside popup.html style tag).
Include a 48x48 icon placeholder reference in manifest (icon path: "icons/icon48.png").
"""

import time

for attempt in range(3):
    try:
        response = client.models.generate_content(
            model="gemini-3-flash-preview", contents=PROMPT
        )
        break
    except Exception as e:
        print(f"Attempt {attempt+1} failed: {e}")
        if attempt < 2:
            print("Waiting 60s before retry...")
            time.sleep(60)
        else:
            raise

text = response.text.strip()
# Strip markdown fences if present
if text.startswith("```"):
    text = text.split("\n", 1)[1]
    text = text.rsplit("```", 1)[0]

files = json.loads(text)

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "dark-mode-plugin")
os.makedirs(OUTPUT_DIR, exist_ok=True)

for filename, content in files.items():
    filepath = os.path.join(OUTPUT_DIR, filename)
    os.makedirs(os.path.dirname(filepath), exist_ok=True) if os.path.dirname(filepath) != OUTPUT_DIR else None
    with open(filepath, "w") as f:
        f.write(content)
    print(f"✅ Created {filename}")

print(f"\n🎉 Chrome plugin generated in: {OUTPUT_DIR}")
print("To install: chrome://extensions → Enable Developer Mode → Load Unpacked → select the folder")
print("Note: Add a 48x48 icon as icons/icon48.png for the extension icon.")

