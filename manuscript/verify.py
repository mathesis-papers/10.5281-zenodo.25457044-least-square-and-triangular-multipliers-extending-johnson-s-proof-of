"""Integer checks for the multiplier formulas. Python 3.9 or newer."""
from math import isqrt


def step(x, y):
    return 3*x + 8*y, x + 3*y


def block(x, y):
    return (y*y - 1, y*y, (x-y)**2 - 1, 9*y*y, (x+y)**2 - 1)


def least(n):
    """Return A400520(n) for a nonnegative integer n."""
    if n < 0:
        raise ValueError("negative index")
    if n < 2:
        return 1
    x, y = 1, 0
    for j in range(1, n+1):
        x, y = step(x, y)
        for product in block(x, y):
            if product > 0 and product % n == 0:
                return product // n
    raise ArithmeticError("rank bound exceeded")


def square(v):
    return isqrt(v)**2 == v


def triangular(v):
    return square(8*v + 1)


def require(condition):
    if not condition:
        raise ArithmeticError("identity failed")


def main():
    # OEIS A400520, revision 26, DATA
    expected = [1,1,18,1,9,3,6,5,15,1,12,48,3,315,100980,1,33,72,2,945,6,195,24,
                26520,5,49,23460,12,50490,1435,4,4488,5017320,16,36,1,1,560019,
                49544003448,105,3,1015,33660,4972379765496,12,91,13260,17282830224,11,25,960498,24]
    require([least(n) for n in range(len(expected))] == expected)
    print(f"A400520 agrees at indices 0 through {len(expected)-1}.")
    limit = 10**6
    direct = [u for u in range(1, limit+1)
              if (square(u) or square(u+1)) and (triangular(u) or triangular(u+1))]
    products, adjacent, roots = [], [0, 1], [0]
    x, y = 1, 0
    for j in range(1, 301):
        x, y = step(x, y)
        roots.append(y)
        a, b, c, d, e = block(x, y)
        require(0 <= a < b < c < d < e < (x+3*y)**2 - 1)
        products.extend(u for u in (a,b,c,d,e) if 0 < u <= limit)
        adjacent.extend([c, d+1, e])
    require(products == direct)
    print(f"All {len(direct)} positive products through {limit} agree with direct enumeration.")
    errors = [adjacent[j] - (35*adjacent[j-3] - 35*adjacent[j-6] + adjacent[j-9])
              for j in range(9, len(adjacent))]
    require(errors[:2] == [1, -1] and not any(errors[2:]))
    print(f"A182334 residuals are 1, -1 at 10, 11 and zero from 12 through {len(adjacent)}.")
    for n in range(1, 101):
        m = next(i for i in range(1, n+1) if i*i % n == 0)
        r = next(i for i in range(1, m+1) if roots[i] % m == 0)
        for j, y in enumerate(roots):
            require((y*y % n == 0) == (j % r == 0))
    print("Simultaneous criterion holds for 1 <= n <= 100 and 0 <= j <= 300.")
    require(roots[2]**2 // 4 == 9 and roots[4]**2 // 4 == 10404)


if __name__ == "__main__":
    main()
