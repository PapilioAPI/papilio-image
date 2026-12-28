from pathlib import Path

from papilio_files.diagnostics import translate
from papilio_files.tools.exceptions import ConversionExc


def ocr(source: str | Path, *, language: str, data_dir: str | Path) -> str:
    from tesserocr import PyTessBaseAPI

    with (
        translate(ConversionExc, "ocr", RuntimeError, OSError),
        PyTessBaseAPI(path=str(data_dir), lang=language) as engine,
    ):
        engine.SetImageFile(str(source))
        return engine.GetUTF8Text()
