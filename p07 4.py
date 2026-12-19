import os
import tempfile
from contextlib import contextmanager
from pathlib import Path


@contextmanager
def draft_report(path):
    path = Path(path)
    parent = path.parent if str(path.parent) else Path(".")

    with tempfile.TemporaryDirectory(dir=parent) as tmpdir:
        draft_path = os.path.join(tmpdir, path.name)

        with open(draft_path, "w", encoding="utf-8") as file:
            yield file

        os.replace(draft_path, path)