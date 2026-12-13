#!/usr/bin/env python3
"""Validate the real catalog and build compact static-site JSON shards."""
import csv
import json
import os
import tempfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data/processed/earthquake_catalog.csv"
XML_DIR = ROOT / "data/raw/extracted"
OUT_DIR = ROOT / "data/processed/web_catalog"
SUMMARY_PATH = ROOT / "data/processed/summary.json"
REQUIRED = ("OriginTime", "LocalMagnitude", "FocalDepth", "EpicenterLongitude", "EpicenterLatitude")


def atomic_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(value, stream, ensure_ascii=False, separators=(",", ":"))
            stream.write("\n")
        os.replace(temp_name, path)
    except Exception:
        try:
            os.unlink(temp_name)
        except OSError:
            pass
        raise


def count_xml_records():
    files = sorted(XML_DIR.glob("CWA-EQ-Catalog-*.xml"))
    if not files:
        raise SystemExit(f"找不到官方 XML 原始資料：{XML_DIR}")
    total = 0
    for path in files:
        try:
            for _, elem in ET.iterparse(path, events=("end",)):
                if elem.tag.rsplit("}", 1)[-1] == "EarthquakeInfo":
                    total += 1
                    elem.clear()
        except (ET.ParseError, OSError) as exc:
            raise SystemExit(f"讀取 XML 失敗（{path.name}）：{exc}")
    return len(files), total


def main():
    if not CSV_PATH.is_file():
        raise SystemExit(f"找不到已整理的實際資料 CSV：{CSV_PATH}")
    xml_file_count, xml_record_count = count_xml_records()
    shards = defaultdict(list)
    year_counts = Counter()
    missing = Counter()
    magnitudes = []
    depths = []
    total = 0
    bad_rows = []
    years = []

    with CSV_PATH.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        columns = set(reader.fieldnames or [])
        absent = set(REQUIRED) - columns
        if absent:
            raise SystemExit("CSV 缺少必要的實際欄位：" + ", ".join(sorted(absent)))
        for line, row in enumerate(reader, start=2):
            total += 1
            try:
                stamp = datetime.fromisoformat((row["OriginTime"] or "").strip())
                if stamp.tzinfo is None:
                    raise ValueError("日期沒有時區資訊")
                y = stamp.year
                mag = float(row["LocalMagnitude"])
                depth = float(row["FocalDepth"])
                lon = float(row["EpicenterLongitude"])
                lat = float(row["EpicenterLatitude"])
            except (TypeError, ValueError) as exc:
                bad_rows.append(f"CSV 第 {line} 行：{exc}")
                continue
            if y < 1990 or y > 2025:
                bad_rows.append(f"CSV 第 {line} 行：年份 {y} 超出本研究期間 1990–2025")
                continue
            years.append(y)
            year_counts[y] += 1
            magnitudes.append(mag)
            depths.append(depth)
            shards[(y // 10) * 10].append([row["OriginTime"].strip(), mag, depth, lon, lat])
            for field in REQUIRED:
                if not (row.get(field) or "").strip():
                    missing[field] += 1

    if bad_rows:
        raise SystemExit("資料驗證失敗，未產生網站資料檔：\n" + "\n".join(bad_rows[:20]))
    if total != xml_record_count:
        raise SystemExit(
            f"CSV/XML 筆數不一致，未更新網站檔案：CSV {total:,} 筆；"
            f"{xml_file_count} 個 XML 共 {xml_record_count:,} 筆。"
        )
    if total == 0:
        raise SystemExit("CSV 沒有可用資料，未產生網站資料檔。")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shard_items = []
    for decade in sorted(shards):
        start = decade
        end = min(decade + 9, 2025)
        name = f"catalog_{start}_{end}.json"
        atomic_json(OUT_DIR / name, shards[decade])
        shard_items.append({"file": name, "start": start, "end": end, "record_count": len(shards[decade])})

    years_present = sorted(year_counts)
    summary = {
        "status": "ready",
        "source_zip": "data/raw/E-A0073-002.zip",
        "source_xml_directory": "data/raw/extracted",
        "source_identity_note": "ZIP dataset code E-A0073-002 and XML dataid identifiers differ in the audit; official confirmation is pending.",
        "period": {"start": min(years_present), "end": max(years_present)},
        "record_count": total,
        "xml_record_count": xml_record_count,
        "xml_file_count": xml_file_count,
        "parseable_datetime_count": sum(year_counts.values()),
        "rows_without_parseable_datetime": missing["OriginTime"],
        "field_missing_counts": {field: missing[field] for field in REQUIRED},
        "year_counts": {str(year): year_counts[year] for year in years_present},
        "magnitude_range": {"min": min(magnitudes), "max": max(magnitudes)},
        "depth_range_km": {"min": min(depths), "max": max(depths)},
        "web_catalog": {"manifest": "web_catalog/manifest.json", "record_format": ["發震時間", "規模 ML", "深度 km", "經度", "緯度"], "shards": shard_items},
        "outputs": ["earthquake_catalog.csv", "annual_counts.csv", "summary.json", "web_catalog/manifest.json"]
    }
    atomic_json(OUT_DIR / "manifest.json", {"record_count": total, "period": summary["period"], "shards": shard_items})
    atomic_json(SUMMARY_PATH, summary)
    print(f"已由 {xml_file_count} 個 XML 驗證 {xml_record_count:,} 筆；CSV 共 {total:,} 筆。")
    print(f"網站靜態目錄已寫入 {OUT_DIR.relative_to(ROOT)}，年份 {min(years_present)}–{max(years_present)}。")
    print("缺漏欄位筆數：" + json.dumps(summary["field_missing_counts"], ensure_ascii=False))


if __name__ == "__main__":
    main()
