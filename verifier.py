"""Contrôles locaux de cohérence. Lancer depuis la racine du projet."""
import csv
import json
from pathlib import Path
import subprocess
import sys
from outils.brier import scores
from outils.indexer import collect

def check(ok, message):
    if not ok:
        raise ValueError(message)

data = json.loads(Path("catalogue.json").read_text(encoding="utf-8"))
with open("catalogue.csv", encoding="utf-8-sig", newline="") as f:
    check(data == list(csv.DictReader(f, delimiter=";")), "Catalogues divergents")
urls = {row["url"] for row in data}
readme = Path("README.md").read_text(encoding="utf-8")
check(len(data) == len(urls) == 10 and urls == set(collect(readme)["depots"]), "Liens incohérents")
sample = collect("github.com/owner/Tron… github.com/owner/Ab... https://[invalid "
                 "github.com/Owner/Project.git https://github.com/owner/project/issues/1")
check(sample["depots"] == ["https://github.com/Owner/Project"] and len(sample["liens"]) == 2,
      "Liens tronqués, mal formés ou en double")
with open("exemple.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
check([round(x, 6) for x in scores(rows)] == [4, .138125, .17125], "Score incorrect")
for invalid in [[],rows+rows,[dict(rows[0],modele="nan")],[dict(rows[0],resultat="2")]]:
    try:
        scores(invalid)
    except ValueError:
        continue
    raise ValueError("Jeu invalide accepté")
output = subprocess.check_output([sys.executable, "outils/modeles.py"], text=True)
check([x.split()[0] for x in output.splitlines()] == [f"{i:02}" for i in range(1,16)], "Modèle manquant")
print("Vérifications réussies")
