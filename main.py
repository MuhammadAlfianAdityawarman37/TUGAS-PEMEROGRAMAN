def cari_nim(mhs_list: list[dict], nim: str) -> dict | None:
    """Mencari data mahasiswa berdasarkan NIM."""
    target = nim.strip()
    return next((mhs for mhs in mhs_list if mhs.get("nim") == target), None)


def main() -> None:
    db = [
        {"nim": "2601", "nama": "Aisyah"},
        {"nim": "2602", "nama": "Aina"},
        {"nim": "2603", "nama": "Aira"},
    ]

    nim_dicari = "2601"
    hasil = cari_nim(db, nim_dicari)

    if hasil:
        print(f"Ditemukan: {hasil['nama']} (NIM: {hasil['nim']})")
    else:
        print(f"Mahasiswa dengan NIM {nim_dicari} tidak ditemukan.")


if __name__ == "__main__":
    main()
