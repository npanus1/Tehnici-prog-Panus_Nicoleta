import argparse
import hashlib
import os

MAGIC = {
    b"\x89PNG": "PNG",
    b"%PDF": "PDF",
    b"PK\x03\x04": "ZIP",
}


def tip(head):
    for semnatura, nume in MAGIC.items():
        if head.startswith(semnatura):
            return nume
    return "necunoscut"


def amprenta_fisier(cale):
    with open(cale, "rb") as f:
        date = f.read()

    return {
        "nume": os.path.basename(cale),
        "tip": tip(date[:8]),
        "sha256": hashlib.sha256(date).hexdigest()[:16],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Analyze file signatures")
    parser.add_argument("file", help="Path to the file to analyze")
    args = parser.parse_args()

def scaneaza(folder):
    rez = []

    for nume in sorted(os.listdir(folder)):
        cale = os.path.join(folder, nume)
        if os.path.isfile(cale):
            rez.append(amprenta_fisier(cale))

    return rez


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", help="Folderul cu fisierele de examinat")
    args = parser.parse_args()

    for fisa in scaneaza(args.folder):
        nume = fisa["nume"]
        tip_fisier = fisa["tip"]
        sha256 = fisa["sha256"]
        print(f"{nume:14} {tip_fisier:11} {sha256}")


if __name__ == "__main__":
    main()