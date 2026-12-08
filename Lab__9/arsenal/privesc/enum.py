import argparse
import json
from pathlib import Path

def citeste_linii(cale):
    linii = []

    with open(cale, encoding="utf-8") as fisier:
        for linie in fisier:
            linie = linie.strip()
            if linie and not linie.startswith("#"):
                linii.append(linie)

    return linii

def nume(cale):
    return cale.rsplit("/", 1)[-1]
def suid_constatari(cale, cale_baza):
    cai_unice = set(citeste_linii(cale))
    baza = set(citeste_linii(cale_baza))

    return [
        {
            "cale": c,
            "nume": nume(c),
            "risc": "mare" if c not in baza else "normal",
        }
        for c in sorted(cai_unice)
    ]


def sudo_constatari(cale):
    rezultate = []

    for linie in citeste_linii(cale):
        regula = tuple(linie.split(" : ", 1))
        user, drept = regula

        rezultate.append({
            "user": user.strip(),
            "drept": drept.strip(),
            "risc": "mare" if "NOPASSWD" in drept else "normal",
        })

    return rezultate


def cron_constatari(cale):
    rezultate = []

    for linie in citeste_linii(cale):
        campuri = linie.split()

        rezultate.append({
            "user": campuri[5],
            "comanda": " ".join(campuri[6:]),
        })

    return rezultate
def enumereaza(folder):
    return {
        "suid": suid_constatari(
            f"{folder}/suid.txt",
            f"{folder}/baza_suid.txt",
        ),
        "sudo": sudo_constatari(f"{folder}/sudo.txt"),
        "cron": cron_constatari(f"{folder}/crontab.txt"),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("capturi")
    parser.add_argument("--json", action="store_true")
    argumente = parser.parse_args()

    raport = enumereaza(argumente.capturi)

    if argumente.json:
        print(json.dumps(raport, indent=2, ensure_ascii=False))
        return

    for categorie, constatari in raport.items():
        mari = [c for c in constatari if c.get("risc") == "mare"]
        print(f"{categorie}: {len(constatari)} gasite, {len(mari)} cu risc mare")

    utilizatori_sudo = {c["user"] for c in raport["sudo"]}
    utilizatori_cron = {c["user"] for c in raport["cron"]}
    utilizatori = utilizatori_sudo | utilizatori_cron
    print("utilizatori implicati:", ", ".join(sorted(utilizatori)))

    cale_raport = Path(__file__).with_name("enum.json")
    with cale_raport.open("w", encoding="utf-8") as fisier:
        json.dump(raport, fisier, indent=2, ensure_ascii=False)

    print("Raport salvat in enum.json")


if __name__ == "__main__":
    main()