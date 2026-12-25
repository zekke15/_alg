import Week14Lambda.Core

namespace Week14Lambda

/-! rfl 成立是因為 Lean 將左右兩側化簡成相同的項。 -/

-- β 歸約與函數行為
theorem p01_identity (x : Nat) : identityFn Nat x = x := by rfl
theorem p02_const (x : Nat) (y : Bool) : constFn Nat Bool x y = x := by rfl
theorem p03_apply (x : Nat) : applyFn Nat Nat (fun n => n + 1) x = x + 1 := by rfl

-- I/K/S/B/C 組合子
theorem p04_I (x : Nat) : combI Nat x = x := by rfl
theorem p05_K (x : Nat) (y : Bool) : combK Nat Bool x y = x := by rfl
theorem p06_S (x : Nat) :
    combS Nat Nat Nat (fun a b => a + b) (fun a => a + 1) x = x + (x + 1) := by rfl
theorem p07_B (x : Nat) :
    combB Nat Nat Nat (fun a => a + 1) (fun a => a * 2) x = x * 2 + 1 := by rfl
theorem p08_C (x y : Nat) :
    combC Nat Nat Nat (fun a b => a + b) y x = x + y := by rfl

-- Church Booleans
theorem p09_true (x y : Nat) : churchTrue Nat x y = x := by rfl
theorem p10_false (x y : Nat) : churchFalse Nat x y = y := by rfl
theorem p11_not_true : churchNot true = false := by rfl
theorem p12_not_false : churchNot false = true := by rfl
theorem p13_and_tt : churchAnd true true = true := by rfl
theorem p14_and_tf : churchAnd true false = false := by rfl
theorem p15_or_ft : churchOr false true = true := by rfl
theorem p16_or_ff : churchOr false false = false := by rfl

-- Church Numerals：此處是 Nat 載體上的編碼。
theorem p17_zero : toNat zero = 0 := by rfl
theorem p18_one : toNat one = 1 := by rfl
theorem p19_two : toNat two = 2 := by rfl
theorem p20_three : toNat three = 3 := by rfl
theorem p21_succ : toNat (succ two) = 3 := by rfl
theorem p22_add : toNat (add two three) = 5 := by rfl
theorem p23_mul : toNat (mul two three) = 6 := by rfl

-- Pair
theorem p24_first : first Nat Bool (makePair Nat Bool 42 true) = 42 := by rfl
theorem p25_second : second Nat Bool (makePair Nat Bool 42 true) = true := by rfl

-- 與第6週避免變數捕獲的概念對照：Lean 的綁定變數具作用域。
theorem p26_shadow (x : Nat) : (fun (_ : Nat) => (fun y : Nat => y)) x 7 = 7 := by rfl
-- 這個例子不是 Python 無型語法的 α-conversion 演算法證明。

end Week14Lambda
