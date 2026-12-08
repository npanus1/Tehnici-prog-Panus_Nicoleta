from pathlib import Path

from arsenal.privesc.enum import citeste_linii, nume


def cai(fisier):
    return set(citeste_linii(fisier))


def main():
    start = Path(__file__).with_name("start")

    baza = cai(start / "baza_suid.txt")
    acum = cai(start / "suid.txt")

    print("baza:", len(baza), "acum:", len(acum))
    noi = acum - baza
    print(len(noi), "SUID noi fata de sistemul curat")

    for cale in sorted(noi):
        print(" ", cale)
    status = {
        cale: "de verificat" if cale in noi else "in baza"
        for cale in sorted(acum)
    }

    de_verificat = [
        nume(cale) for cale, eticheta in status.items()
        if eticheta == "de verificat"
    ]

    print("Nume noi de verificat:", de_verificat)
if __name__ == "__main__":
    main()