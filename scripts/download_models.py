"""Download the age and gender model files from the GitHub release.

The two .caffemodel files are large binary files, so they are published as a
release asset instead of being stored directly in the Git repository.
Run this script once after cloning the project:

    python scripts/download_models.py
"""

import os
import urllib.request
import zipfile

RELEASE_URL = (
    "https://github.com/Mehvish6627/face-recognition-attendance-system/"
    "releases/download/v1.0/models.zip"
)

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_DIR = os.path.join(ROOT_DIR, "data", "models")
ZIP_PATH = os.path.join(MODELS_DIR, "models.zip")
EXPECTED_FILES = {
    "age_deploy.prototxt",
    "age_net.caffemodel",
    "gender_deploy.prototxt",
    "gender_net.caffemodel",
}


def main():
    os.makedirs(MODELS_DIR, exist_ok=True)

    if EXPECTED_FILES.issubset(set(os.listdir(MODELS_DIR))):
        print("Model files are already present in data/models.")
        return

    print("Downloading model files from the GitHub release...")
    urllib.request.urlretrieve(RELEASE_URL, ZIP_PATH)

    print("Extracting model files...")
    with zipfile.ZipFile(ZIP_PATH) as archive:
        for member in archive.infolist():
            filename = os.path.basename(member.filename)
            if filename in EXPECTED_FILES:
                target = os.path.join(MODELS_DIR, filename)
                with archive.open(member) as source, open(target, "wb") as output:
                    output.write(source.read())

    os.remove(ZIP_PATH)

    missing = EXPECTED_FILES.difference(os.listdir(MODELS_DIR))
    if missing:
        raise RuntimeError(f"Missing model files after extraction: {sorted(missing)}")

    print("Done. Model files are ready in data/models.")


if __name__ == "__main__":
    main()
