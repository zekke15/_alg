"""Show recursive truth-table enumeration for two CNF formulas."""
from collections.abc import Iterator
Literal = tuple[str, bool]
Formula = tuple[tuple[Literal, ...], ...]

def assignments(names: tuple[str, ...], values: tuple[bool, ...] = ()) -> Iterator[dict[str, bool]]:
    if len(values) == len(names):
        yield dict(zip(names, values))
        return
    yield from assignments(names, values + (False,))
    yield from assignments(names, values + (True,))

def satisfies(formula: Formula, assignment: dict[str, bool]) -> bool:
    return all(any(assignment[name] == positive for name, positive in clause) for clause in formula)

def run_case(label: str, expression: str, formula: Formula) -> None:
    names = tuple(sorted({name for clause in formula for name, _ in clause}))
    total = 2 ** len(names)
    print(f'[{label}] {expression}')
    for checked, assignment in enumerate(assignments(names), start=1):
        values = ', '.join(f'{name}={value}' for name, value in assignment.items())
        result = satisfies(formula, assignment)
        print(f'  {checked}. {values} -> {result}')
        if result:
            print(f'  Result: SAT | checked {checked}/{total}')
            return
    print(f'  Result: UNSAT | checked {total}/{total}')

def main() -> None:
    sat = ((('x', True), ('y', True)), (('x', False),))
    unsat = sat + ((('y', False),),)
    run_case('Case A', '(x OR y) AND NOT x', sat)
    print()
    run_case('Case B', '(x OR y) AND NOT x AND NOT y', unsat)

if __name__ == '__main__':
    main()
