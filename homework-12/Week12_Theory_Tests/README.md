# 第 12 週：計算理論自動化測試補充

本資料夾可合併至既有 `homework_12`，保留原本 `README.md`、`sat_demo.py`、`sat_results.txt`。新增 DFA、`a^n b^n` 語言辨識與 SAT 的自動化測試。

## 測試涵蓋

| 模組 | 接受／成立 | 拒絕／不成立 |
|---|---|---|
| DFA 偶數個 0 | `""`, `1`, `00`, `010` | `0`, `10`, `000`, 非二進位字元 |
| 文法 `a^n b^n`, n≥1 | `ab`, `aabb`, `aaabbb` | 空字串、`aab`, `abb`, `abab` |
| SAT | `(x OR y) AND NOT x` | `(x OR y) AND NOT x AND NOT y` |

## 執行

請在 `homework_12` 根目錄執行（Python 3.9+，不需額外安裝套件）：

```bash
python -m unittest discover -s tests -v
```

單獨檢查 DFA 或文法：

```bash
python -c "from automata import even_zeros, anbn; print(even_zeros('010'), anbn('aabb'))"
```

預期輸出 `True True`。

## 測試設計

- DFA：每讀到一個 `0` 就在偶數與奇數狀態間切換；遇到非 `0`、`1` 字元拒絕。
- `a^n b^n`：先將每個 `a` 壓入堆疊，再由每個 `b` 彈出；順序錯誤、數量不等或 n=0 均拒絕。
- SAT：沿用原有 `sat_demo.py` 的 `assignments`、`satisfies`、`run_case`，驗證指派數、唯一解、無解及輸出訊息。

## AI 使用說明

本次程式、測試與說明由 ChatGPT 協助產生；測試使用 Python 標準函式庫 `unittest` 實際執行。繳交前應自行閱讀、理解及確認執行結果。

## 參考

- https://github.com/ccc115a/alg/tree/main/04-理論/01-計算理論
- https://github.com/over-over-STEAK/_alg/tree/main/homework_12
