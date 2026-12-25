# Lean 4 邏輯證明學習紀錄

## 一、作業目的

這份作業透過 Lean 4 的命題邏輯證明，說明我理解了「Lean 證明什麼」及「為何證明完成」。我選擇的例子是合取交換律：`P ∧ Q ↔ Q ∧ P`。

## 二、我看懂 Lean 證明什麼？

命題 `P ∧ Q ↔ Q ∧ P` 的意思是：對任何命題 P、Q，「P 且 Q」和「Q 且 P」在邏輯上等價。

其中 `∧` 表示「且」，`↔` 表示「若且唯若」。要證明等價，必須證明兩個方向：

1. 假設 `P ∧ Q`，能推出 `Q ∧ P`。
2. 假設 `Q ∧ P`，能推出 `P ∧ Q`。

這個證明不需要假設 P 或 Q 本身一定為真，而是證明無論 P、Q 是什麼命題，上述邏輯關係都成立。

## 三、Lean 4 程式碼

檔案：`Main.lean`

```lean
theorem and_comm_example (P Q : Prop) : P ∧ Q ↔ Q ∧ P := by
  constructor
  · intro h
    exact And.intro h.right h.left
  · intro h
    exact And.intro h.right h.left
```

### 每一行的意思

- `theorem and_comm_example (P Q : Prop)`：宣告要證明的定理，P 和 Q 都是命題。
- `: P ∧ Q ↔ Q ∧ P`：指定證明目標為合取交換律。
- `by`：開始使用 tactic 撰寫證明。
- `constructor`：把雙向等價拆成兩個方向，各自證明。
- `intro h`：假設目前方向的前提成立，將它命名為 h。
- `h.left`、`h.right`：分別取得合取命題中的左、右兩部分。
- `And.intro h.right h.left`：依指定順序組合兩個證據，構造出目標合取命題。
- `exact`：提供與當前目標型別完全相符的證明項，完成該目標。

## 四、為什麼這樣就算證明完畢？

Lean 採用「命題即型別、證明即該型別的項目」（Curry–Howard correspondence）的觀念。當我們宣告 `P ∧ Q ↔ Q ∧ P` 時，Lean 要求提供一個符合這個命題型別的證明項。

`constructor` 產生兩個子目標；每個子目標都必須被正確的證明項填滿。兩個方向都完成後，Lean 不再有未解決目標，並由核心型別檢查器檢查證明項是否正確，因此定理才能被接受。

這不等於「測試幾個輸入都成功」：測試只能檢查有限案例，而這個證明對所有命題 P、Q 都成立。它也不是因為程式印出 `True` 才算證明成功。

**注意：**上述結論以沒有使用 `sorry`、額外不可信公理或其他繞過證明的機制為前提；`sorry` 可讓檔案暫時通過檢查，但不能當作真正完成證明。

## 五、如何執行與確認

1. 依官方說明安裝 Lean 4 與 VS Code 的 Lean 4 擴充功能。
2. 開啟 `Main.lean`，查看 Lean 的 Infoview。
3. 將游標移至證明最後，確認沒有剩餘 goals，且沒有錯誤訊息。
4. 若已安裝 Lean 4 命令列工具，可在本資料夾執行：

```bash
lean Main.lean
```

正常情況下，命令結束且沒有錯誤訊息，即表示檔案已通過 Lean 檢查。

## 六、我學到什麼？

我以前以為數學證明只要把推理過程寫得合理就好，但使用 Lean 後，我發現每一步都要符合明確的邏輯規則。這次我理解了 `intro` 是引入假設，`constructor` 是拆解要證明的結構，`exact` 是提供符合目標的證據。

我也理解了「證明完成」和「程式可以執行」不一樣：Lean 會檢查每個證明項是否符合命題的型別，不能只靠幾組測試案例來取代通用的數學證明。

## 七、AI 使用說明

本作業有使用 ChatGPT 協助整理 Lean 4 語法、程式範例、逐行說明及 README 文字。我需要自行在 Lean 4 環境執行程式、確認無錯誤與無未完成目標，並理解每一步的邏輯意義。**此 README 的範例尚未在本次製作環境中實際執行 Lean 驗證，不宣稱已完成本機測試。**

## 八、參考資料

1. [Lean minilib](https://github.com/ccc-lean/lean-minilib/)
2. [minilib 邏輯章節（舊版）](https://ccc-lean.github.io/lean-minilib-books/book/html/Logic.html)
3. [Lean 官方安裝與使用手冊](https://lean-lang.org/install/manual/)
4. [用 Lean 學 AI 數學證明](https://cccbook.github.io/cccbook2026/電腦/數學/用Lean學AI數學證明/)
5. [用 Lean 學數學](https://cccbook.github.io/cccbook2026/電腦/數學/用Lean學數學/)
