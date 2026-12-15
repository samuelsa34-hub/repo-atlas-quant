"""Comparaison hors ligne de deux séries de probabilités binaires."""
import csv
import sys

def scores(rows):
    seen = set()
    totals = [0.0, 0.0]
    for row in rows:
        key = row["id"].strip()
        y = int(row["resultat"])
        if not key or key in seen or y not in (0, 1):
            raise ValueError(f"Identifiant ou résultat invalide pour {key}")
        seen.add(key)
        for i, name in enumerate(("modele", "marche")):
            p = float(row[name])
            if not 0 <= p <= 1:
                raise ValueError(f"Probabilité invalide pour {key}")
            totals[i] += (p - y) ** 2
    if not seen:
        raise ValueError("Aucune observation")
    return len(seen), totals[0]/len(seen), totals[1]/len(seen)

if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8-sig", newline="") as f:
        n, model, market = scores(csv.DictReader(f))
    print(f"{n} observations | modèle {model:.6f} | marché {market:.6f}")
