"""Download the published WASP-39 b PRISM archive and verify its checksum."""
import hashlib
from pathlib import Path
from urllib.request import urlopen
import zipfile

URL = "https://zenodo.org/records/7388032/files/W39_PRISM_data.zip?download=1"
MD5 = "72b84bcb77a175b31f207751ca9e7e7e"
DEST = Path(__file__).resolve().parent.parent / "data" / "raw" / "W39_PRISM_data.zip"

def main():
    DEST.parent.mkdir(parents=True, exist_ok=True)
    temporary = DEST.with_suffix(".part")
    digest = hashlib.md5()
    with urlopen(URL, timeout=120) as response, temporary.open("wb") as out:
        while chunk := response.read(1024 * 1024):
            digest.update(chunk)
            out.write(chunk)
    if digest.hexdigest() != MD5:
        temporary.unlink()
        raise ValueError("Archive checksum mismatch")
    temporary.replace(DEST)
    with zipfile.ZipFile(DEST) as archive:
        for item in archive.infolist():
            print(item.filename, item.file_size)

if __name__ == "__main__":
    main()
