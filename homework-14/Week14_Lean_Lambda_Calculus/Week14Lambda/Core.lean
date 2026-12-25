/-!
# 第14週：Lambda Calculus in Lean 4
第6週 Python 解譯器處理無型、具名稱的 lambda 語法與 α/β 歸約。
本檔改以 Lean 4 的有型函數、定義化簡與證明重現相關概念。
注意：不是把 Python parser 原封不動移植到 Lean。
-/
namespace Week14Lambda

-- 1. 三種核心構造：變數 x、抽象 fun x => x、應用 (fun x => x) a。
def identityFn (α : Type) : α → α := fun x => x
def constFn (α β : Type) : α → β → α := fun x _ => x
def applyFn (α β : Type) : (α → β) → α → β := fun f x => f x

-- 2. 經典組合子 I、K、S、B、C。
def combI (α : Type) : α → α := fun x => x
def combK (α β : Type) : α → β → α := fun x _ => x
def combS (α β γ : Type) : (α → β → γ) → (α → β) → α → γ :=
  fun f g x => f x (g x)
def combB (α β γ : Type) : (β → γ) → (α → β) → α → γ :=
  fun f g x => f (g x)
def combC (α β γ : Type) : (α → β → γ) → β → α → γ :=
  fun f y x => f x y

-- 3. Church Boolean：同型選擇函數（型別化 Church encoding）。
def churchTrue (α : Type) : α → α → α := fun x _ => x
def churchFalse (α : Type) : α → α → α := fun _ y => y
-- 使用 Bool 作為選擇結果，以避免 Lean 中多型函數的高階型別限制。
def churchNot (b : Bool) : Bool := if b then false else true
def churchAnd (p q : Bool) : Bool := if p then q else false
def churchOr (p q : Bool) : Bool := if p then true else q

-- 4. Church Numerals：固定載體 Nat，展示重複套用函數。
abbrev ChurchNat := (Nat → Nat) → Nat → Nat
def zero : ChurchNat := fun _ x => x
def one : ChurchNat := fun f x => f x
def two : ChurchNat := fun f x => f (f x)
def three : ChurchNat := fun f x => f (f (f x))
def succ (n : ChurchNat) : ChurchNat := fun f x => f (n f x)
def add (m n : ChurchNat) : ChurchNat := fun f x => m f (n f x)
def mul (m n : ChurchNat) : ChurchNat := fun f x => m (n f) x
def toNat (n : ChurchNat) : Nat := n (fun x => x + 1) 0

-- 5. Church pair：型別化的資料對與投影。
def makePair (α β : Type) (a : α) (b : β) : α × β := (a, b)
def first (α β : Type) (p : α × β) : α := p.1
def second (α β : Type) (p : α × β) : β := p.2

end Week14Lambda
