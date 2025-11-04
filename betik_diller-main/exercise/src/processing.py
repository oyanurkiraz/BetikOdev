def stats(rows: list[dict]) -> dict:
    if not rows:
        return {"clean_rows": [], "count": 0, "avg_age": 0, "by_city": {}}

    ages = [r["age"] for r in rows if "age" in r]
    by_city = {}
    for r in rows:
        city = r.get("city", "")
        by_city[city] = by_city.get(city, 0) + 1

    count = len(rows)
    avg_age = (sum(ages) / len(ages)) if ages else 0

    return {"clean_rows": rows, "count": count, "avg_age": avg_age, "by_city": by_city}


def build_report(st: dict) -> str:
    lines = []
    lines.append("Rapor")
    lines.append("")
    lines.append(f"Geçerli kayıt sayısı: {st.get('count', 0)}")
    lines.append(f"Ortalama yaş: {st.get('avg_age', 0):.2f}")
    lines.append("Şehir dağılımı:")
    for c, n in st.get("by_city", {}).items():
        lines.append(f"{c}: {n}")
    return "\n".join(lines) + "\n"

