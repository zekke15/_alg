import Week14Lambda.Proofs

open Week14Lambda

-- #eval：執行例子；example：由 Lean kernel 驗證等式。
#eval identityFn Nat 9
#eval combK Nat Bool 7 false
#eval churchTrue String "YES" "NO"
#eval churchFalse String "YES" "NO"
#eval churchNot true
#eval churchAnd true false
#eval churchOr false true
#eval toNat zero
#eval toNat one
#eval toNat two
#eval toNat three
#eval toNat (succ three)
#eval toNat (add two three)
#eval toNat (mul two three)
#eval first Nat Bool (makePair Nat Bool 42 true)
#eval second Nat Bool (makePair Nat Bool 42 true)

example : identityFn Nat 9 = 9 := by rfl
example : combK Nat Bool 7 false = 7 := by rfl
example : churchTrue Nat 10 20 = 10 := by rfl
example : churchFalse Nat 10 20 = 20 := by rfl
example : toNat (add one two) = 3 := by rfl
example : toNat (mul two two) = 4 := by rfl
example : toNat (succ zero) = 1 := by rfl
example : first Nat Bool (makePair Nat Bool 3 false) = 3 := by rfl
example : second Nat Bool (makePair Nat Bool 3 false) = false := by rfl
