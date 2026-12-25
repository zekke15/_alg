# 第14週習題：使用 Lean 4 重做 Lambda Calculus

> 主題：從第六週 Python Lambda Calculus 解譯器，延伸到 Lean 4 的函數定義與形式化證明。

## 一、專案目的

第六週我使用 Python 製作 Lambda Calculus 解譯器，包含 tokenizer、parser、AST、自由變數、α 改名、避免變數捕獲、β 歸約、normal order、Church Boolean 和自動化測試。第十四週選擇老師建議的 **「重做 Lambda Calculus」**，利用 Lean 4 的有型函數系統，重新表示 Lambda 的基本概念，並證明相關運算性質。

**重要差別**：第六週是「自行實作無型 Lambda Calculus 解譯器」；第十四週是「使用 Lean 的有型函數及型別檢查器做形式化證明」，不是把 Python 的 AST、α-conversion 與 substitution 演算法完整移植。因此本專案的證明不等於已證明第六週 Python 解譯器對所有輸入皆正確。

第六週原始作業：https://github.com/zekke15/_alg/tree/main/homework-6

## 二、專案檔案

```text
Week14_Lean_Lambda_Calculus/
├── lean-toolchain             # Lean 4.36.0
├── lakefile.toml              # Lake 專案設定
├── Week14Lambda.lean          # 專案匯入入口
├── Week14Lambda/
│   ├── Core.lean              # I/K/S/B/C、Church Boolean、Church Nat、Pair
│   ├── Proofs.lean            # 26 個定理
│   └── Tests.lean             # 16 個 #eval、9 個 example
├── docs/
│   ├── WEEK6_COMPARISON.md    # 第6週與第14週比較
│   ├── PROOF_EXPLANATION.md   # 為何 Lean 證明完畢
│   └── TEST_CHECKLIST.md      # VS Code 驗證紀錄
├── week6_reference/
│   └── README.md              # 第6週原始 GitHub 檔案連結
└── README.md
```

## 三、如何安裝與執行（Windows / VS Code）

1. 安裝 VS Code：https://code.visualstudio.com/
2. 依照 https://lean-lang.org/install/ 安裝 Lean 4 / elan。
3. 在 VS Code 安裝 **Lean 4** 擴充套件。
4. 將 ZIP 解壓縮，以 VS Code 的 **File → Open Folder** 開啟專案根目錄。
5. 開啟終端機，依序輸入：

```powershell
lake --version
lean --version
lake build
lake env lean Week14Lambda/Tests.lean
```

**預期**：`lake build` 成功完成；`lake env lean Week14Lambda/Tests.lean` 會顯示 `#eval` 的數值與布林結果，且不出現 Lean error。初次執行可能下載 Lean toolchain。若找不到 `lake`，重新開啟 VS Code 終端機並確認 elan 已安裝。

## 四、我看懂 Lean 證明什麼？

### 4.1 β 歸約：恆等函數

```lean
def identityFn (α : Type) : α → α := fun x => x

theorem p01_identity (x : Nat) : identityFn Nat x = x := by rfl
```

`fun x => x` 是接收 x 並回傳 x 的函數。Lean 展開 `identityFn` 並進行 β 歸約後，左邊等於 `x`，右邊也是 `x`，因此 `rfl` 能完成證明。這對應第六週的 `(λx.x) a → a`。

### 4.2 K 組合子：選擇第一個參數

```lean
def combK (α β : Type) : α → β → α := fun x _ => x

theorem p05_K (x : Nat) (y : Bool) : combK Nat Bool x y = x := by rfl
```

K 收到 x 與 y 後回傳 x，和第六週 Church TRUE `λx.λy.x` 的概念相同。

### 4.3 Church Numerals：數字用函數次數表示

```lean
def two : ChurchNat := fun f x => f (f x)

theorem p19_two : toNat two = 2 := by rfl
```

Church 數字 2 不是直接儲存整數 2，而是把函數 f 套用兩次。`toNat` 使用加一函數及起始值 0，將其轉成方便觀察的自然數。此實作使用 **Nat 固定載體**，不是完全多型的 Church numeral。

### 4.4 Pair：取出第一與第二個元素

`makePair` 使用 Lean 的內建 `Prod` 型別，`first` 與 `second` 取出第一、第二個值。這是**型別化資料對的類比示範**，不是純函數 Church pair 的原始編碼。

## 五、為什麼這樣就算證明完畢？

Lean 遵循 **命題即型別（Propositions as Types）**：

- 命題是一個需要被證明的型別。
- 證明是一個符合該型別的項（term）。
- `by rfl` 使用等式的反身性，並允許 Lean 將定義展開、化簡後判斷兩側是否相同。
- Lean 核心型別檢查器檢查證明項。當所有目標完成且檢查通過，就表示**該定理的陳述**已經獲得形式化證明。

例如 `identityFn Nat x = x`，不是只拿幾組 x 測試，而是針對任意 `x : Nat` 進行證明。反之，`#eval` 只會計算具體例子，**不等於證明所有輸入都正確**。

注意：`rfl` 並非能證明任何數學命題；只有等式兩側在 Lean 的定義化簡下相等時才能使用。

## 六、完成內容與測試方式

- 3 個 Lambda 基本函數：identity、const、apply。
- 5 個經典組合子：I、K、S、B、C。
- Church Boolean 選擇函數及 Bool 邏輯示例。
- 固定 Nat 載體的 Church numerals：0、1、2、3、succ、add、mul。
- Lean 型別化 Pair 與投影。
- **26 個 `theorem`**，涵蓋基本函數、組合子、Boolean、Numerals、Pair 與變數遮蔽。
- **16 個 `#eval` 與 9 個 `example`**，涵蓋具體運算及 Lean 證明。

請在本機執行 `lake build`，並在 `docs/TEST_CHECKLIST.md` 填寫真實測試結果與截圖。**本 ZIP 製作環境未安裝 Lean，尚未完成實際 Lean 編譯；請勿把「程式碼已撰寫」誤寫成「已實測編譯成功」。**

## 七、學習心得

第六週我主要理解 Lambda 表達式如何被 Python 解譯器解析與化簡，並透過測試比對輸出。第十四週學到 Lean 的 `fun`、型別、`theorem`、`by`、`rfl`，理解「算出一個答案」和「證明對所有符合條件的值都成立」的差異。我也注意到 Lean 是有型語言，不能直接把無型 Lambda Calculus 的所有表達式照搬，例如自我套用 `x x` 在一般簡單型別設定下無法直接表達。

## 八、AI 使用說明

本專案由 ChatGPT 協助設計架構、撰寫 Lean 範例、定理、中文 README 與測試清單。使用者仍須閱讀各項證明、在 VS Code 安裝 Lean 4、實際執行 `lake build`、修正可能的版本差異，並截圖記錄測試。AI 產生的程式碼不能取代 Lean 核心的編譯與證明驗證。

## 九、參考資料

1. 第六週原始專案：https://github.com/zekke15/_alg/tree/main/homework-6
2. 老師第十四週參考：https://github.com/ccc115a/alg/tree/main/_more/homework/week14-lean
3. Lean 4 官方安裝：https://lean-lang.org/install/
4. Lean 官方手冊：https://lean-lang.org/doc/reference/latest/
5. lean-minilib：https://github.com/ccc-lean/lean-minilib/
6. Lean AI 參考：https://github.com/ccc-lean/leanai
7. minimath：https://github.com/ccc-lean/minimath
