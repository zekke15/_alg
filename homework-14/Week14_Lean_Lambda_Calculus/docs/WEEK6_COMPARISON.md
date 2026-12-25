# 第6週 → 第14週比較

| 項目 | 第6週 Python | 第14週 Lean 4 |
|---|---|---|
| 核心目的 | 解譯無型 Lambda 表達式 | 在有型函數系統定義與證明 |
| 表達式 | `Var`、`Abs`、`App` AST | `fun x => ...`、函數應用 |
| β 歸約 | 自己撰寫 substitution 與 reduction | Lean 的定義化簡與 `rfl` |
| α 改名 | `first_required_alpha` 避免變數捕獲 | Lean 綁定變數與作用域由核心語言處理 |
| Church Boolean | 無型 λ 項 | 選擇函數 + Bool 邏輯示例 |
| Church Numerals | 可用解譯器解析 λ 項 | Nat 固定載體上的函數編碼 |
| 測試 | Python unittest | `#eval`、`example`、`theorem` |
| 成果限制 | 測試不能保證所有輸入正確 | 證明只涵蓋已寫出的 Lean 命題 |

## 對應例子

第6週：`(\x.x) a → a`；第14週：`identityFn Nat x = x`，`by rfl`。

第6週：`((\x.\y.x) YES) NO → YES`；第14週：`churchTrue String "YES" "NO" = "YES"`。

第6週：`(\x.\y.x) y` 需 α 改名避免捕獲；第14週 Lean 的 `fun` 變數具有語言層級的作用域，這份專案**沒有形式化驗證第6週的 α 改名演算法**。
