import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))

from generate_certificate import generate_certificate

TEMPLATE_PATH = str(ROOT / "certificate_template.png")
FONT_PATH = str(ROOT / "timesbd.ttf")
OUTPUT_FILE = str(ROOT / "test_certificate.png")

TEST_DATA = {
    "name": "TEST USER",
    "project_title": "Sample Project Title",
    "team_name": "TEST TEAM",
    "course": "B.Tech",
    "year": "2nd",
    "semester": "4th"
}

if __name__ == "__main__":
    generate_certificate(
        TEST_DATA,
        OUTPUT_FILE,
        template_path=TEMPLATE_PATH,
        font_path=FONT_PATH,
    )
    print(f"Test certificate generated: {OUTPUT_FILE}")
