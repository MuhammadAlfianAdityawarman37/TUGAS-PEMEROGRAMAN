def cari_nim(mhs_list: list[dict], nim: str) -> dict | None:
    for mhs in mhs_list:
        if mhs["nim"] == nim:
            return mhs
    return None
db = [
    {"nim": "2601", "nama": "Aisyah"},
    {"nim": "2602", "nama": "Aina"},
    {"nim": "2603", "nama": "Aira"},
     ]
print(cari_nim(db, "2601"))