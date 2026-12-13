# 分析輸出

本目錄的事件 CSV 與圖表由中央氣象署官方歷史地震 XML 轉換及分析產生。`FocalDepth` 單位為公里（km），依政府資料標準平臺「地震資料表」欄位定義（https://schema.gov.tw/lists/147）。

此批歷史目錄的年度檔案說明標示規模 3 以上，結果不代表所有微小地震。目錄筆數可能因人工定位作業而增減或有缺漏；不得將目錄計數解讀為完整發生率或預測。資料來源識別碼的稽核差異詳見 `../metadata/field_mapping.json` 與 `../metadata/xml_audit.json`。

## 靜態網站資料

`summary.json` 與 `web_catalog/` 由 `python scripts/build_catalog.py` 產生。建置程式會由官方 XML 更新目錄 CSV，再將筆數與 36 個原始 XML 中的 EarthquakeInfo 筆數比對；不一致時會停止，不會輸出網站資料。`web_catalog/manifest.json` 列出四個十年分檔及筆數，JSON 每筆欄位依序為發震時間、LocalMagnitude、FocalDepth（km）、經度、緯度。網站載入摘要與分檔後會再次核對筆數。

GitHub Pages workflow 只公開網站、五張 PNG、`summary.json`、manifest 與 JSON 分檔，不公開 ZIP/XML 或完整 CSV。JSON 是官方目錄資料的緊湊格式，不含虛構紀錄。
