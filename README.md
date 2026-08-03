# PE Cover Pages Generator

Automated tool for generating Physical Education (PE) coursework cover page PDFs from student CSV data and Jinja2 HTML templates.

## Overview

This project reads student records from a CSV file, selects assets and templates dynamically without repetition, and generates a unified PDF document containing cover pages for each student using WeasyPrint.

## Project Structure

- `main.py`: Main entry point for processing CSV data and compiling the PDF output.
- `assets/`
  - `data/`: Contains CSV files with student records.
  - `templates/`: HTML/Jinja2 cover page templates (`circles.html`, `masonry.html`, `origin.html`, `scatter.html`).
  - `sprints/`: Image assets for sprinting/athletics.
  - `netball/`: Image assets for ball sports.
  - `gymnastics/`: Image assets for gymnastics.
- `dist/PE Cover Pages.pdf`: Generated output PDF file directory and location.
- `.gitignore`: Specifies files and directories excluded from version control.

## Setup and Installation

1. Clone or navigate to the repository directory.
2. Create and activate a Python virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. Install required dependencies:
   ```bash
   pip install jinja2 weasyprint
   ```

## Usage

Run the main script to generate the cover pages PDF:

```bash
python main.py
```

Upon execution, the script will:
- Read student names and candidate numbers from the CSV file.
- Assign images from each category (sprints, netball, gymnastics) without repetition.
- Select cover page templates (circles, masonry, origin, scatter) in round-robin fashion.
- Render and merge all pages into `dist/PE Cover Pages.pdf`.

## Customization

- Templates: Modify or add HTML templates in `assets/templates/`.
- Assets: Add or replace image files in the category folders under `assets/`.
- School Information: Update default configuration variables (`SCHOOL_NAME`, `CURRENT_YEAR`, etc.) in `main.py`.
