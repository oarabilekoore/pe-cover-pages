import csv
from datetime import datetime
import os
import random
from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML

BASE_DIR = os.path.expanduser("~/Projects/PE-Cover-Pages")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
TEMPLATES_DIR = os.path.join(ASSETS_DIR, "templates")
DATA_FILE = os.path.join(ASSETS_DIR, "data", "PE Student List - Students .csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "dist")
OUTPUT_PDF = os.path.join(OUTPUT_DIR, "PE Cover Pages.pdf")

SCHOOL_NAME = "GABANE JUNIOR SECONDARY SCHOOL"
CURRENT_YEAR = datetime.now().year

env = Environment(loader=FileSystemLoader(TEMPLATES_DIR))


class NonRepeatingPicker:
    """Selects items randomly from a pool without repeating until all items have been used."""
    def __init__(self, items):
        self.original_items = list(items)
        self.pool = []
        self.last_item = None

    def next(self):
        if not self.original_items:
            return ""
        if not self.pool:
            new_pool = list(self.original_items)
            random.shuffle(new_pool)
            if len(new_pool) > 1 and new_pool[-1] == self.last_item:
                new_pool.insert(0, new_pool.pop())
            self.pool = new_pool

        item = self.pool.pop()
        self.last_item = item
        return item


def get_category_images(category_folder):
    folder_path = os.path.join(ASSETS_DIR, category_folder)
    try:
        images = [os.path.abspath(os.path.join(folder_path, f))
                  for f in os.listdir(folder_path)
                  if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
        return sorted(images)
    except FileNotFoundError:
        return []


def generate_pdfs():
    template_files = [f for f in os.listdir(TEMPLATES_DIR) if f.endswith('.html')]
    if not template_files:
        print(f"No HTML templates found in {TEMPLATES_DIR}")
        return

    print(f"Loaded {len(template_files)} templates: {', '.join(sorted(template_files))}")

    # Initialize non-repeating pickers for each category and templates
    sprints_picker = NonRepeatingPicker(get_category_images("sprints"))
    netball_picker = NonRepeatingPicker(get_category_images("netball"))
    gymnastics_picker = NonRepeatingPicker(get_category_images("gymnastics"))
    template_picker = NonRepeatingPicker(template_files)

    html_snippets = []
    processed_count = 0
    row_count = 1  # Starting at 1 to account for header row

    print("\n--- Reading CSV Data ---")

    with open(DATA_FILE, mode='r', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)
        reader.fieldnames = [name.strip() for name in reader.fieldnames if name]

        for row in reader:
            row_count += 1
            student_name = row.get("Student Name", "").strip()
            candidate_number = row.get("Candidate Number", "").strip()

            if not student_name and not candidate_number:
                print(f"Row {row_count}: Skipped (Empty row)")
                continue

            student = {
                "student_name": student_name,
                "candidate_number": candidate_number,
                "school": SCHOOL_NAME,
                "year": CURRENT_YEAR,
                "img_sprints": sprints_picker.next(),
                "img_netball": netball_picker.next(),
                "img_gymnastics": gymnastics_picker.next()
            }

            chosen_template_file = template_picker.next()
            template = env.get_template(chosen_template_file)

            rendered_html = template.render(
                student=student,
                school=SCHOOL_NAME,
                year=CURRENT_YEAR
            )
            html_snippets.append(rendered_html)

            processed_count += 1
            print(f"Row {row_count}: Added {student_name} (Template: {chosen_template_file})")

    print(f"\n--- Summary ---")
    print(f"Total students processed: {processed_count}")

    if not html_snippets:
        print("No student data found to render.")
        return

    master_html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <style>
            @page {{ size: A4; margin: 0; }}
            body {{ margin: 0; padding: 0; background-color: #ffffff; }}
        </style>
    </head>
    <body>
        {''.join(html_snippets)}
    </body>
    </html>
    """

    print("Compiling PDF...")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    HTML(string=master_html).write_pdf(OUTPUT_PDF)
    print(f"Success! Merged PDF saved to: {OUTPUT_PDF}")


if __name__ == "__main__":
    generate_pdfs()
