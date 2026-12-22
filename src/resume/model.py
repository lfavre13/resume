from datetime import date
from typing import Annotated

from pydantic import (
    AfterValidator,
    BaseModel,
    FilePath,
    ValidationError,
)

from resume.utils import to_uristring

_VALID_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}


def _validate_image_path(path: FilePath) -> FilePath:
    if path.suffix not in _VALID_IMAGE_EXTENSIONS:
        raise ValidationError(
            f"'{path}' should have one of the following suffixes : {_VALID_IMAGE_EXTENSIONS}"
        )
    return path


def _get_content_type(suffix: str):
    match (suffix):
        case ".jpg" | ".jpeg":
            return "image/jpeg"
        case ".png":
            return "image/png"
        case ".webp":
            return "image/webp"
    return "image/jpg"


class Timed(BaseModel):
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


class Link(BaseModel):
    title: str
    text: str
    href: str


class Header(BaseModel):
    title: str
    picture: None | Annotated[FilePath, AfterValidator(_validate_image_path)]
    paragraphs: list[str]
    links: list[Link]

    @property
    def picture_uristring(self) -> str | None:
        if self.picture is None:
            return None
        return to_uristring(
            self.picture.read_bytes(), _get_content_type(self.picture.suffix)
        )


class Experience(Timed):
    company: str
    job_title: str
    projects: list[str]
    stack: list[str]


class Education(Timed):
    location: str
    milestones: list[str]


class Other(BaseModel):
    title: str
    bullet_points: list[str]


class Resume(BaseModel):
    header: Header
    skills: list[str]
    experiences: list[Experience]
    education: list[Education]
    other: list[Other]
