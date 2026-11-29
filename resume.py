import argparse
import base64
import html
import io
import json
import locale
import os
from datetime import date
from pathlib import Path

import jinja2
import pydantic
from pypdf import PdfWriter
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.print_page_options import PrintOptions

# Nécéssaire pour les mois de l'année en français
locale.setlocale(locale.LC_ALL, "fr_FR.UTF-8")

RESUME_HTML_TEMPLATE = "resume.html.jinja"
RESUME_HTML = "resume.html"
RESUME_MD_TEMPLATE = "resume.md.jinja"
RESUME_MD = "README.md"
RESUME_PDF = "resume.pdf"

JINJA_ENV = jinja2.Environment(
    loader=jinja2.PackageLoader("resume", package_path="templates"),
    trim_blocks=True,
    lstrip_blocks=True,
    autoescape=True,
)


class Timed(pydantic.BaseModel):
    start_date: date
    end_date: date | None

    @property
    def time_descriptor(self):
        start = self.start_date.strftime("%B %Y").capitalize()
        end = (
            "Aujourd'hui"
            if self.end_date is None
            else self.end_date.strftime("%B %Y").capitalize()
        )

        return f"{start.capitalize()} - {end}"


class Link(pydantic.BaseModel):
    title: str
    text: str
    href: str


class Header(pydantic.BaseModel):
    picture: str
    title: str
    paragraphs: list[str]
    links: list[Link]


class Experience(Timed):
    company: str
    job_title: str
    projects: list[str]
    stack: list[str]


class Education(Timed):
    location: str
    milestones: list[str]


class Other(pydantic.BaseModel):
    title: str
    bullet_points: list[str]


class Resume(pydantic.BaseModel):
    header: Header
    skills: list[str]
    experiences: list[Experience]
    education: list[Education]
    other: list[Other]


def render_html_and_pdf(resume: Resume):
    template = JINJA_ENV.get_template(RESUME_HTML_TEMPLATE)
    with open(RESUME_HTML, "w+") as fd:
        fd.write(template.render(resume=resume))

    # Rendering the HTML page  and printing to pdf in a Selenium Chrome webdriver
    print_options = PrintOptions()
    print_options.orientation = "portrait"
    print_options.scale = 0.9
    print_options.page_height = 29.7
    print_options.page_width = 21
    print_options.shrink_to_fit = True
    print_options.background = True
    print_options.margin_top = 1
    print_options.margin_left = 1
    print_options.margin_bottom = 1
    print_options.margin_right = 1

    options = Options()
    options.add_argument("--headless")

    driver = webdriver.Chrome(options=options)
    driver.get(f"file://{Path(os.getcwd(), RESUME_HTML)}")

    pdf_base64 = driver.print_page(print_options=print_options)

    # PDF compression
    pdf_writer = PdfWriter(clone_from=io.BytesIO(base64.b64decode(pdf_base64)))
    pdf_writer.compress_identical_objects(
        remove_duplicates=True, remove_unreferenced=True
    )
    for pdf_page in pdf_writer.pages:
        for pdf_image in pdf_page.images:
            pdf_image.replace(pdf_image.image, quality=80)
        pdf_page.compress_content_streams()
    pdf_writer.write(RESUME_PDF)


def render_markdown(resume: Resume):
    template = JINJA_ENV.get_template(RESUME_MD_TEMPLATE)
    with open(RESUME_MD, "w+") as fd:
        fd.write(template.render(resume=resume))


def command_schema(_: argparse.Namespace):
    print(json.dumps(Resume.model_json_schema(), ensure_ascii=False, indent=4))


def command_render(args: argparse.Namespace):
    resume = Resume.model_validate_json(Path(args.file).read_text())
    render_html_and_pdf(resume)
    render_markdown(resume)


def parse_args() -> argparse.Namespace:
    argument_parser = argparse.ArgumentParser()

    subparsers = argument_parser.add_subparsers()

    parser_schema = subparsers.add_parser(
        "schema",
        description="Affiche le schema de json attendu par la commande 'render' dans la sortie standard",
    )
    parser_schema.set_defaults(func=command_schema)

    parser_render = subparsers.add_parser(
        "render", description="Construit le CV au format HTML, PDF et Markdown."
    )
    parser_render.add_argument(
        "file", help="Le fichier JSON au format spécifié par la commande 'render'"
    )
    parser_render.set_defaults(func=command_render)

    return argument_parser.parse_args()


def main():
    args = parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
