import argparse
import json

from arsenal.aparare.parse_auth import citeste_esecuri, pe_ip

def suspecti(counts, prag=10):
    if prag < 1:
        raise ValueError(f"prag invalid: {prag} (cel putin 1)")

    rezultat = []
    for ip, n in counts.most_common():
        if n >= prag:
            rezultat.append((ip, n))

    return rezultat

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("log")
    parser.add_argument("--prag", type=int, default=10)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    esecuri = citeste_esecuri(args.log)
    counts = pe_ip(esecuri)
    suspecte = suspecti(counts, args.prag)

    if args.json:
        raport = {
            "esecuri": len(esecuri),
            "pe_ip": dict(counts),
            "suspecti": suspecte,
        }
        print(json.dumps(raport, indent=2))
        return

    print(f"Esecuri de autentificare: {len(esecuri)}")
    for ip, n in counts.most_common():
        print(f"  {ip}: {n}")

    print(f"Suspecti (prag {args.prag}):")
    for ip, n in suspecte:
        print(f"  {ip}  ({n} incercari)  BRUTE FORCE")


if __name__ == "__main__":
    main()