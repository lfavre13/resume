import json
from pathlib import Path
from typing import Any, Callable

import yaml
from pydantic import ValidationError

from resume.exception import UserException
from resume.model import Resume


def _get_object(input_file: Path) -> object:
    """
    Tries to parse the file's content with yaml or json format,
    and returns the python object obtained with the first match.

    Args:
        input_file (Path): path of the input file.

    Raises:
        UserException: if the input file isn't valid yaml or json

    Returns:
        object: the python object resulting from the yaml or json parsing.
    """
    file_data = input_file.read_bytes()
    last_exc = None

    load_functions: list[Callable[[bytes], Any]] = [yaml.safe_load, json.loads]

    for func in load_functions:
        try:
            return func(file_data)
        except Exception as e:
            last_exc = e

    raise UserException(f"{input_file} isn't valid yaml or json.") from last_exc


def validate_input(input_file: Path) -> Resume:
    """
    Validates the input object against the schema

    Args:
        obj (object): The input object.

    Raises:
        UserException: if the input file isn't valid.
    Returns:
        Resume: the validated Resume object
    """
    obj = _get_object(input_file)

    try:
        return Resume.model_validate(obj)
    except ValidationError as e:
        raise UserException(
            f"{input_file} isn't a valid resume object.\n{e.errors()}"
        ) from e
