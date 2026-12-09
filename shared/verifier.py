import json

with open("shared/compatibilite.json", encoding="utf-8") as f:
    table = json.load(f)["receveurs"]

assert len(table) == 8, "il doit y avoir 8 groupes"
for receveur, donneurs in table.items():
    assert donneurs[0] == receveur, f"{receveur} : le groupe identique doit venir en premier"
    assert len(donneurs) == len(set(donneurs)), f"{receveur} : doublon"
assert table["AB+"] == ["AB+", "AB-", "A+", "A-", "B+", "B-", "O+", "O-"]
assert table["O-"] == ["O-"]
print("compatibilite.json OK")
