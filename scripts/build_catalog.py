#!/usr/bin/env python3
"""Parse the extracted official CWA XML catalog into CSV without inventing values."""
import csv, json
from collections import Counter
from datetime import datetime
from pathlib import Path
import xml.etree.ElementTree as ET
from build_web_catalog import main as build_web_catalog

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/raw/extracted"
OUT = ROOT / "data/processed"
NS = "{urn:cwa:gov:tw:cwacommon:0.1}"
FIELDS = ["OriginTime", "EpicenterLongitude", "EpicenterLatitude", "FocalDepth", "LocalMagnitude", "StationNumber", "PhaseNumber", "MinimumEpicenterDistance", "gap", "rms", "erh", "erz", "Quality", "ReviewStatus"]

def main():
    xml_files = sorted(SOURCE.glob("CWA-EQ-Catalog-*.xml"))
    if not xml_files:
        raise SystemExit("找不到 data/raw/extracted/CWA-EQ-Catalog-*.xml；請先確認 ZIP 已解壓。")
    OUT.mkdir(parents=True, exist_ok=True)
    counts = Counter(); total = 0; malformed = 0
    csv_path = OUT / "earthquake_catalog.csv"
    with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["source_file"] + FIELDS, extrasaction="ignore")
        writer.writeheader()
        for path in xml_files:
            root = ET.parse(path).getroot()
            records = root.findall(".//" + NS + "EarthquakeInfo")
            for rec in records:
                row = {node.tag.split("}")[-1]: (node.text or "").strip() for node in list(rec)}
                row["source_file"] = path.name
                writer.writerow(row)
                total += 1
                try:
                    dt = datetime.fromisoformat(row.get("OriginTime", ""))
                    counts[dt.year] += 1
                except ValueError:
                    malformed += 1
    with (OUT / "annual_counts.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f); writer.writerow(["year", "count"])
        for year in range(1990, 2026): writer.writerow([year, counts[year]])
    summary = {"status":"ready", "source_zip":"data/raw/E-A0073-002.zip", "source_identity_note":"XML dataid header mismatch is documented in data/metadata/field_mapping.json and xml_audit.json; confirm before publication.", "period":{"start":"1990","end":"2025"}, "record_count":total, "parseable_datetime_count":sum(counts.values()), "rows_without_parseable_datetime":malformed, "datasets":["E-A0073-002 ZIP; XML header identifier needs confirmation"], "outputs":["earthquake_catalog.csv","annual_counts.csv"]}
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    # Validate the CSV against the original XML records and create the static
    # JSON shards consumed by GitHub Pages. The exporter fails closed on mismatch.
    build_web_catalog()
    print(f"已由 {len(xml_files)} 個 XML 寫出 {total} 筆目錄記錄至 {csv_path.relative_to(ROOT)}")
    if malformed: print(f"警告：{malformed} 筆日期無法解析，詳見 summary.json")
    print("下一步：python scripts/prepare_chart_data.py，然後執行 plots/ 內五個 GNUplot 腳本。")

if __name__ == "__main__": main()
