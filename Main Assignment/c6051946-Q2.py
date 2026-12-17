import sympy as sp

TOLERANCE = 1e-10
MAX_ITERATIONS = 100


def newton_raphson(g, dg, x0):
    x = x0
    for _ in range(MAX_ITERATIONS):
        try:
            slope = dg(x)
            if slope == 0:
                return None
            step = g(x) / slope
            x -= step
            if abs(step) < TOLERANCE:
                return x if abs(g(x)) < 1e-6 else None
        except (OverflowError, ValueError):
            return None
    return None


def find_roots(g, dg, start=-10.0, stop=20.0, spacing=0.1):
    roots = []
    for i in range(round((stop - start) / spacing) + 1):
        root = newton_raphson(g, dg, start + i * spacing)
        if root is not None and all(abs(root - r) > 1e-6 for r in roots):
            roots.append(root)
    return sorted(roots)


def main():
    x = sp.symbols("x")
    expression = sp.sin(x**2 + 3) - (sp.exp(x) - 5 * x**3 + 6 * x**2 - 4)
    derivative = sp.diff(expression, x)
    g = sp.lambdify(x, expression, "math")
    dg = sp.lambdify(x, derivative, "math")

    roots = find_roots(g, dg)
    if not roots:
        print("No solutions were found.")
        return

    print(f"Found {len(roots)} solutions:")
    for number, root in enumerate(roots, start=1):
        print(f"  x{number} = {root:.10f}")


if __name__ == "__main__":
    main()
