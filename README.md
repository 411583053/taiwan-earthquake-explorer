# 台灣地震資料探索與防災資訊平台

研究期間：1990–2025｜繁體中文互動網站｜中央氣象署歷史地震目錄

## 研究規劃
主要資料為中央氣象署 E-A0073-002「歷史地震目錄」，並預留 E-A0073-001「本年度資料」整合。請從中央氣象署開放資料平台 <https://opendata.cwa.gov.tw/> 搜尋代碼下載。歷史 ZIP 已匯入並解析。此批年度檔案描述標示為規模 3 以上的地震目錄，不代表所有微小地震。所有統計均由可追溯的官方目錄資料計算。

## 結構
- `app/` 繁體中文互動網站（篩選、即時計算圖表與紀錄表格）
- `data/raw/` 官方原始檔（保留原樣）
- `data/processed/` 程式產生的結果
- `data/metadata/` 來源紀錄、欄位對照與雜湊清單
- `scripts/` Python 資料整理與分析
- `plots/` GNUplot 腳本
- `paper/` LaTeX 論文與 Zotero BibTeX 接口
- `notebook/` Gemini Notebook 來源清單

## 使用流程
1. 原始 ZIP 保留於 `data/raw/E-A0073-002.zip`，解壓副本位於 `data/raw/extracted/`。
2. XML 欄位對照及盤點結果見 `data/metadata/field_mapping.json`、`data/metadata/xml_audit.json`。XML 標頭代碼與 ZIP 檔名不一致，正式引用前須向官方來源核實。
3. 產生正式事件 CSV、年度紀錄數、`summary.json` 及網站使用的四個十年 JSON 分檔：`python scripts/build_catalog.py`。此流程比對 CSV 與原始 XML 筆數；不一致時停止。原始 ZIP/XML 不會被修改。
4. 產生規模、深度、散布與月份統計表：`python scripts/prepare_chart_data.py`。由專案根目錄執行 `gnuplot plots/annual_count.gp`、`gnuplot plots/magnitude_distribution.gp`、`gnuplot plots/depth_distribution.gp`、`gnuplot plots/magnitude_depth_scatter.gp`、`gnuplot plots/monthly_distribution.gp` 產生五張繁體中文圖表。
5. 在專案根目錄執行 `python -m http.server 8000`，再開啟 <http://localhost:8000/app/> 預覽網站。互動探索依賴部署在同一 GitHub Pages 網站下的 `summary.json` 與 `web_catalog/` 靜態資料分檔，不使用私有 API。
6. GitHub Actions 只組裝網站、五張 PNG、摘要及 JSON 分檔；推送到 `main` 後自動部署。原始 ZIP/XML、完整 CSV、論文與簡報不會放入網站部署成品。
7. XeLaTeX 編譯：`xelatex paper/main.tex`、`bibtex main`，再重編兩次。

## 資料說明與研究限制
本研究資料為規模 3 以上的歷史地震目錄，不涵蓋所有微小地震。中央氣象署產品說明指出，目錄筆數可能因人工定位及品質控管而增減或有缺漏；目錄數不應解讀為完整發生率或預測。`FocalDepth` 單位為公里（km），依政府資料標準平臺「地震資料表」欄位定義（<https://schema.gov.tw/lists/147>）。

ZIP 檔名標示 E-A0073-002，但 XML 標頭 dataid 觀察到 E-A0073-001 或 A0073-001。此來源識別差異尚未解決，已保留於 `data/metadata/field_mapping.json` 及 `data/metadata/xml_audit.json`，正式引用前須向中央氣象署核實。年度目錄紀錄數不等同完整發生率。

## 下一步
- [ ] 向中央氣象署核實 ZIP 內 XML 的 dataid 與檔名代碼不一致情形及欄位單位
- [ ] 查核 E-A0073-001 格式、更新頻率與整合/去重規則
- [ ] 查核官方授權、資料字典及震央地名資料是否另有來源
- [ ] 執行分析並核對結果、圖表與論文引用
