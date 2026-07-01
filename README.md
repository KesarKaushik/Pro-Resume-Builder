# Pro-Resume-Builder
<<<<<<< HEAD

A professional, modular Desktop Application for building resumes and cover letters, built entirely in Python using Tkinter.

## Features
- **Modern Tkinter GUI:** Clean interface with customizable themes (Dark/Light mode).
- **Live Preview:** Real-time text-based preview of both your Resume and Cover Letter.
- **Rich Data Management:** Dedicated tabs for Personal Info, Education, Experience, Projects, and Categorized Skills.
- **PDF & Text Export:** Export your generated resume and cover letter to highly formatted PDF or clean TXT files.
- **Built-in Photo Editor:** Upload, crop, and apply Black & White filters to your profile picture directly within the app.
- **Auto-Save functionality:** Never lose your work; state is automatically saved to a local JSON file.
- **Customization:** Choose between multiple color palettes, typography options, and layout templates.

## Architecture
This project follows a clean, MVC-inspired (Model-View-Controller) architecture to separate logic, state, and presentation:
* `models/`: Dataclasses representing the application state and user data.
* `ui/`: Tkinter interface components, broken down by tab and feature.
* `generators/`: Logic for exporting models into PDF or Text formats.
* `utils/`: Global helpers, constants, theme management, and JSON Save/Load logic.

## Installation

1. **Clone or download the repository.**
2. **Ensure you have Python 3.8+ installed.**
3. **Install the required dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

## Usage

To launch the application, run the main entry point:

```bash
python main.py
```

## Keyboard Shortcuts

- **Ctrl+S:** Manually save data
- **Ctrl+E:** Export resume to PDF
- **Ctrl+T:** Toggle Light/Dark theme
- **Ctrl+Q:** Quit application

## Notes

### PDF fonts (FPDF)
This app uses **FPDF** for PDF export. FPDF core fonts are limited (no built-in TTF font registration). If you select **Garamond** in the UI, the PDF generator will fall back to a supported core font to avoid `FPDF error: undefined font`.

### Skills categories
The Skills tab organizes skills into **categories** (stored in `model.categories`). On load, the first available category is auto-selected; adding/removing categories updates the list and refreshes skills.

## Project Structure

```text
Pro-Resume-Builder/
├── main.py
├── requirements.txt
├── README.md
├── models/
│   ├── personal.py
│   ├── education.py
│   ├── experience.py
│   ├── project.py
│   ├── skill.py
│   ├── cover_letter.py
│   └── resume.py
├── generators/
│   ├── pdf_generator.py
│   └── text_generator.py
├── ui/
│   ├── app.py
│   ├── header.py
│   ├── personal_tab.py
│   ├── education_tab.py
│   ├── experience_tab.py
│   ├── projects_tab.py
│   ├── skills_tab.py
│   ├── cover_letter_tab.py
│   ├── preview_tab.py
│   └── photo_editor.py
├── utils/
│   ├── helpers.py
│   ├── json_manager.py
│   ├── theme.py
│   └── constants.py
├── assets/      # (Place icons or static images here)
└── exports/     # (Generated PDFs, text files, and JSON saves go here)
```

## Built With

- **Python**
- **Tkinter** (Standard GUI library)
- **FPDF** (PDF generation)
- **Pillow (PIL)** (Image processing)

=======
An easy-to-use Resume Builder built with Python to help users create professional resumes quickly.
>>>>>>> 911191f703f89041f33a08a8509f7666d19f4567
