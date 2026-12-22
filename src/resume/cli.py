import argparse
import json
from pathlib import Path

from resume.input import validate_input
from resume.model import Resume
from resume.render import render_pdf, render_plaintext


def command_schema(_: argparse.Namespace):
    print(json.dumps(Resume.model_json_schema(), ensure_ascii=False, indent=4))


def command_render(args: argparse.Namespace):
    file_path = Path(args.input_file)
    resume = validate_input(file_path)

    file_content = render_plaintext(resume, Path("resume.html.jinja"))

    Path("out.html").write_text(file_content)

    if args.pdf:
        Path("out.pdf").write_bytes(render_pdf(file_content))


def parse_args() -> argparse.Namespace:
    argument_parser = argparse.ArgumentParser()

    subparsers = argument_parser.add_subparsers(required=True)

    parser_schema = subparsers.add_parser(
        "schema",
        description='Displays the json schema expected to be used with the "render" command.',
    )
    parser_schema.set_defaults(func=command_schema)

    parser_render = subparsers.add_parser(
        "render", description="Construit le CV au format HTML, PDF et Markdown."
    )

    parser_render.add_argument(
        "input_file",
        help="The JSON or YAML file that contains the resume's information, based on the schema returned by the schema command.",
    )

    parser_render.add_argument(
        "--pdf",
        action="store_true",
        help="If set, renders the template as plain text then used chrome's/selenium's printToPdf to render it as pdf.",
    )

    parser_render.set_defaults(func=command_render)

    return argument_parser.parse_args()
