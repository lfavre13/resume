import base64
import io
from pathlib import Path

import jinja2
from pypdf import PdfWriter
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.print_page_options import PrintOptions

from resume.model import Resume
from resume.utils import to_uristring

JINJA_ENV = jinja2.Environment(
    loader=jinja2.PackageLoader("resume", package_path="./templates"),
    trim_blocks=True,
    lstrip_blocks=True,
    autoescape=True,
)


def render_plaintext(resume: Resume, template_path: Path):
    template = JINJA_ENV.get_template(str(template_path))
    return template.render(resume=resume)


def render_pdf(web_page: str) -> bytes:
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
    driver.get(to_uristring(web_page.encode(), "text/html"))

    pdf_base64 = driver.print_page(print_options=print_options)

    # PDF compression
    pdf_writer = PdfWriter(clone_from=io.BytesIO(base64.b64decode(pdf_base64)))
    pdf_writer.compress_identical_objects(
        remove_duplicates=True, remove_unreferenced=True
    )
    for pdf_page in pdf_writer.pages:
        for pdf_image in pdf_page.images:
            if pdf_image.image is not None:
                pdf_image.replace(pdf_image.image, quality=80)
        pdf_page.compress_content_streams()

    output = io.BytesIO()
    pdf_writer.write(output)
    return output.getvalue()
