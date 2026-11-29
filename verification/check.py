from itertools import product
def in_cone(w):
    a,b,c = w
    return min(w) >= 0 and b+c >= a
def ceiling(w):
    a,b,c = w
    return (0,0,0) if a<0 else (a,0,a) if b<0 else (a,b,max(c,0,a-b))
def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))
grid = list(product(range(-4,5),repeat=3))
cone = [x for x in product(range(9),repeat=3) if in_cone(x)]
for w in grid:
    p = ceiling(w)
    assert in_cone(p) and p >= w
    assert p == min(z for z in cone if z >= w)
x,y = (1,1,0),(1,0,1)
assert in_cone(x) and in_cone(y)
assert sub(x,ceiling(sub(x,y))) == (1,0,0)
assert not in_cone((1,0,0))
print(f"Checked {len(grid)} ceilings by brute force and the exact closure witness.")
