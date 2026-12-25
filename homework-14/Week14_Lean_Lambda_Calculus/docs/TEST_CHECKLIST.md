# Lean 4 VS Code 驗證紀錄

## 執行步驟

1. 用 VS Code 開啟專案根目錄。
2. 安裝 Lean 4 擴充套件與 elan。
3. 終端機執行 `lake --version`。
4. 終端機執行 `lake build`。
5. 終端機執行 `lake env lean Week14Lambda/Tests.lean`。
6. 確認 `Week14Lambda/Proofs.lean` 內所有定理均無錯誤、無 `sorry`。
7. 將結果截圖放入 `screenshots/`（自行新增）。

## 請自行填寫

- 執行日期：____________
- Lean 版本：____________
- VS Code 版本：____________
- `lake build`：□ 成功 □ 失敗
- `Tests.lean`：□ 成功 □ 失敗
- 截圖檔名：____________
- 遇到的錯誤與修正：____________

**本專案產出環境沒有 Lean 編譯器，這份清單不是實際測試紀錄。**
