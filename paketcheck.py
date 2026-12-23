"""Read-only integrity check for the published USB ZIP, optionally against upstream."""
import argparse
import hashlib
from pathlib import Path
from zipfile import BadZipFile, ZipFile

INSTALLER = "CIC-MSD80-USB-Installation.zip"
INSTALLER_SHA256 = "2e78eeb5154c8b40ee04dd2c267bea5574157d9ae34d58021786913a3a848740"
ORIGINAL_SHA256 = "a72a7d6d2dbcbfe99dde407acd00f0b6ed7e271c61a7cb944e01c28194a65c63"


def check_digest(path, expected):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    if digest.hexdigest() != expected:
        raise ValueError(f"{path.name} weicht vom dokumentierten Archiv ab.")


def verify(package, original=None):
    check_digest(package, INSTALLER_SHA256)
    with ZipFile(package) as usb:
        names = usb.namelist()
        if len(set(names)) != 115 or len(names) != 115 or usb.testzip() is not None:
            raise ValueError("Dateiliste oder ZIP-Prüfsumme fehlerhaft.")
        print("USB-Paket stimmt mit der veröffentlichten Fassung überein (115 Dateien).")
        if original is None:
            return
        check_digest(original, ORIGINAL_SHA256)
        with ZipFile(original) as source:
            wanted = {name for name in source.namelist()
                      if not name.startswith(("plugins/bmw-diagnostics/",
                                              "licenses/cic-bmw-diagnostics/"))}
            if set(names) != wanted:
                raise ValueError("Die Auswahl der Dateien weicht vom Original ab.")
            for name in names:
                if usb.read(name) != source.read(name):
                    raise ValueError(f"Abweichung in {name}")
        print("Alle 115 Dateien sind bytegleich mit den Dateien des Ausgangsarchivs.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--usb", type=Path, default=Path(__file__).with_name(INSTALLER),
                        help="Pfad zur Installations-ZIP")
    parser.add_argument("--original", type=Path, help="Vollständiges Entwicklerarchiv")
    args = parser.parse_args()
    try:
        verify(args.usb, args.original)
    except (OSError, ValueError, BadZipFile) as exc:
        parser.exit(1, f"Prüfung abgebrochen. {exc}\n")


if __name__ == "__main__":
    main()
