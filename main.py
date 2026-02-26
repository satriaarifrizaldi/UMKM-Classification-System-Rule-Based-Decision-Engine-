import csv
from collections import Counter


class UMKMClassifier:

    @staticmethod
    def classify(pendapatan, karyawan, lama_usaha):

        if pendapatan > 500_000_000:
            return "Premium"

        if pendapatan > 300_000_000 and karyawan >= 20:
            return "Premium"

        if pendapatan < 50_000_000:
            return "Small Business"

        if pendapatan < 100_000_000 and karyawan < 5:
            return "Small Business"

        if 50_000_000 <= pendapatan <= 500_000_000:
            if karyawan >= 5 and lama_usaha >= 2:
                return "Medium Business"

        return "Small Business"


# 🔹 Fungsi Format Rupiah
def format_rupiah(angka):
    return "Rp{:,.0f}".format(angka).replace(",", ".")


def display_table(data):
    print("\n=== UMKM Classification Table ===\n")

    header = f"{'Nama Usaha':25} {'Pendapatan':20} {'Karyawan':10} {'Lama Usaha':12} {'Kategori':18}"
    print(header)
    print("-" * len(header))

    for row in data:
        pendapatan_format = format_rupiah(int(row['Pendapatan']))

        print(f"{row['Nama Usaha']:25} "
              f"{pendapatan_format:20} "
              f"{row['Karyawan']:10} "
              f"{row['Lama Usaha']:12} "
              f"{row['Kategori']:18}")


def main():
    file_name = "data_umkm.csv"
    results = []

    with open(file_name, mode='r') as file:
        reader = csv.DictReader(file)

        for row in reader:
            pendapatan = int(row["Pendapatan"])
            karyawan = int(row["Karyawan"])
            lama_usaha = int(row["Lama Usaha"])

            kategori = UMKMClassifier.classify(pendapatan, karyawan, lama_usaha)

            row["Kategori"] = kategori
            results.append(row)

    display_table(results)

    # Statistik
    categories = [row["Kategori"] for row in results]
    stats = Counter(categories)

    print("\n=== Statistik ===")
    for kategori, jumlah in stats.items():
        print(f"{kategori}: {jumlah}")


if __name__ == "__main__":
    main()