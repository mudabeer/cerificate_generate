import argparse
import json
import os
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_TEMPLATE = os.path.join(BASE_DIR, "certificate_template.png")
DEFAULT_FONT = os.path.join(BASE_DIR, "timesbd.ttf")
DEFAULT_FONT_SIZE_NAME = 45
DEFAULT_FONT_SIZE_OTHER = 38

NAME_BOX = (250, 584, 1720, 690)
PROJECT_BOX = (330, 630, 1730, 760)
TEAM_BOX = (360, 675, 1730, 830)
COURSE_BOX = (520, 728, 990, 900)
YEAR_BOX = (1030, 728, 1500, 900)
SEM_BOX = (1500, 728, 1720, 900)

TEST_DATA = {
    "name": "TEST USER",
    "project_title": "Sample Project Title",
    "team_name": "TEST TEAM",
    "course": "B.Tech",
    "year": "2nd",
    "semester": "4th"
}


def load_font(font_path, size):
    try:
        return ImageFont.truetype(font_path, size)
    except OSError:
        return ImageFont.load_default()


def draw_centered_text(draw, box, text, font):
    left, top, right, bottom = box
    bbox = draw.textbbox((0, 0), str(text), font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    x = left + ((right - left) - text_width) / 2
    y = top + ((bottom - top) - text_height) / 2
    draw.text((x, y), str(text), fill="black", font=font)


def generate_certificate(data, output_file, template_path=DEFAULT_TEMPLATE, font_path=DEFAULT_FONT):
    if not os.path.exists(template_path):
        raise FileNotFoundError(f"Template file not found: {template_path}")

    image = Image.open(template_path)
    draw = ImageDraw.Draw(image)

    font_name = load_font(font_path, DEFAULT_FONT_SIZE_NAME)
    font_other = load_font(font_path, DEFAULT_FONT_SIZE_OTHER)

    draw_centered_text(draw, NAME_BOX, data["name"].upper(), font_name)
    draw_centered_text(draw, PROJECT_BOX, data["project_title"].upper(), font_other)
    draw_centered_text(draw, TEAM_BOX, data["team_name"].upper(), font_other)
    draw_centered_text(draw, COURSE_BOX, data.get("course", "B.Tech").upper(), font_other)
    draw_centered_text(draw, YEAR_BOX, str(data["year"]).upper(), font_other)
    draw_centered_text(draw, SEM_BOX, str(data["semester"]).upper(), font_other)

    image.save(output_file)
    return output_file


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate a certificate from JSON data or a built-in test sample."
    )

    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--test",
        action="store_true",
        help="Generate a test certificate using built-in sample data",
    )
    group.add_argument(
        "--data",
        default=os.path.join(BASE_DIR, "data.json"),
        help="Path to a JSON file with certificate fields",
    )

    parser.add_argument(
        "--output",
        help="Output certificate filename (default based on input or test mode)",
    )
    parser.add_argument(
        "--template",
        default=DEFAULT_TEMPLATE,
        help="Path to the certificate template PNG",
    )
    parser.add_argument(
        "--font",
        default=DEFAULT_FONT,
        help="Path to the TrueType font file",
    )

    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()

    if args.test:
        data = TEST_DATA
        default_output = os.path.join(BASE_DIR, "test_certificate.png")
    else:
        if not os.path.exists(args.data):
            raise FileNotFoundError(f"Data file not found: {args.data}")
        with open(args.data, "r", encoding="utf-8") as file:
            data = json.load(file)

        safe_name = data.get("name", "certificate").strip().replace(" ", "_")
        default_output = os.path.join(BASE_DIR, f"{safe_name}_certificate.png")

    output_path = args.output or default_output
    os.makedirs(os.path.dirname(output_path) or BASE_DIR, exist_ok=True)

    result = generate_certificate(
        data,
        output_path,
        template_path=args.template,
        font_path=args.font,
    )
    print("Certificate generated:", result)
