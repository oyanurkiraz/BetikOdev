from pathlib import Path
from src.dosya_islemleri import read_csv, write_json, write_text
from src.processing import stats, build_report

def main():
    base_dir = Path(__file__).resolve().parent.parent
    data_dir = base_dir / "data"

    read_doc = data_dir / "people.csv"
    write_stats = data_dir / "stats.json"
    write_clean = data_dir / "cleaned_people.json"
    write_txt = data_dir / "stats_txt.txt"

    rows = read_csv(str(read_doc))

    st = stats(rows)

    write_json(str(write_clean), st["clean_rows"])

    stats_for_write = {
        "count": st["count"],
        "avg_age": st["avg_age"],
        "by_city": st["by_city"]
    }
    write_json(str(write_stats), stats_for_write)

    write_text(str(write_txt), build_report(st))

    print("bitti")

if __name__ == "__main__":
    main()
