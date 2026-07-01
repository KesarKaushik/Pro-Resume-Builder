import os

# Application Metadata
APP_NAME = "Pro-Resume-Builder"
APP_VERSION = "1.0.0"

# Directory Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
EXPORTS_DIR = os.path.join(BASE_DIR, "exports")

# Ensure export directory exists
os.makedirs(EXPORTS_DIR, exist_ok=True)

# Default File Paths
DEFAULT_SAVE_FILE = os.path.join(EXPORTS_DIR, "resume_data.json")
DEFAULT_PDF_EXPORT = os.path.join(EXPORTS_DIR, "My_Resume.pdf")
DEFAULT_TXT_EXPORT = os.path.join(EXPORTS_DIR, "My_Resume.txt")
DEFAULT_COVER_LETTER_PDF = os.path.join(EXPORTS_DIR, "Cover_Letter.pdf")
DEFAULT_COVER_LETTER_TXT = os.path.join(EXPORTS_DIR, "Cover_Letter.txt")

# UI Configuration Options
FONT_OPTIONS = [
    "Arial", 
    "Helvetica", 
    "Times", 
    "Courier", 
    "Garamond"
]

TEMPLATE_OPTIONS = [
    "Classic", 
    "Modern"
]

# Color Palette Options (Name to Hex Mapping)
COLOR_OPTIONS = {
    "Black": "#000000",
    "Navy Blue": "#000080",
    "Dark Grey": "#333333",
    "Burgundy": "#800020",
    "Forest Green": "#228B22",
    "Teal": "#008080"
}

# Default Skill Categories
DEFAULT_SKILL_CATEGORIES = [
    "Programming Languages",
    "Frameworks & Libraries",
    "Tools & Technologies",
    "Soft Skills",
    "Spoken Languages"
]

# UI Dimensions
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
SPLASH_DELAY_MS = 2000
AUTOSAVE_INTERVAL_MS = 300000  # 5 minutes