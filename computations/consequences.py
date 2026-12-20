# Checks of the classical facts used in Section 7 of the paper.
import cypari2, json
pari = cypari2.Pari(); pari.allocatemem(2*10**9); pari.set_real_precision(38)
out = {}

def squarefree(n): return bool(pari.issquarefree(n))

# (1) congruent number curves E_n: y^2 = x^3 - n^2 x. Root number and Tunnell's counts.
def tunnell(n):
    A = B = 0
    import math
    R = int(math.isqrt(n)) + 1
    if n % 2:
        for x in range(-R, R+1):
            for y in range(-R, R+1):
                for z in range(-R, R+1):
                    if 2*x*x + y*y + 32*z*z == n: A += 1
                    if 2*x*x + y*y + 8*z*z == n: B += 1
    else:
        for x in range(-R, R+1):
            for y in range(-R, R+1):
                for z in range(-R, R+1):
                    if 8*x*x + 2*y*y + 64*z*z == n: A += 1
                    if 8*x*x + 2*y*y + 16*z*z == n: B += 1
    return A, B
rows = []; bad_root = []; bad_tunnell = []
for n in range(1, 301):
    if not squarefree(n): continue
    E = pari.ellinit([0, 0, 0, -n*n, 0])
    w = int(pari.ellrootno(E))
    if (w == -1) != (n % 8 in (5, 6, 7)): bad_root.append(n)
    A, B = tunnell(n)
    L1 = abs(complex(pari.lfun(E, 1)))
    vanish = L1 < 1e-20
    if vanish != (2*A == B): bad_tunnell.append((n, A, B, L1))
    rows.append((n, w, A, B, vanish))
out['congruent'] = dict(checked=len(rows), root_number_mismatches=bad_root, tunnell_mismatches=bad_tunnell)
print('congruent numbers: checked', len(rows), 'squarefree n <= 300; root mismatches', bad_root, '; Tunnell mismatches', bad_tunnell)

# (2) Sylvester: x^3 + y^3 = p is y^2 = x^3 - 432 p^2.
bad = []; cnt = 0
for p in pari.primes(200):
    p = int(p)
    if p < 5: continue
    E = pari.ellinit([0, 0, 0, 0, -432*p*p]); w = int(pari.ellrootno(E)); cnt += 1
    if (w == -1) != (p % 9 in (4, 7, 8)): bad.append((p, w))
out['sylvester'] = dict(checked=cnt, mismatches=bad)
print('Sylvester: checked', cnt, 'primes 5 <= p; mismatches', bad)

# (3) w(E^d) = chi_d(-N) w(E) for fundamental d coprime to N.
bad = []; cnt = 0
for lab, a in {'11a1': [0,-1,1,-10,-20], '37a1': [0,0,1,-1,0], '389a1': [0,1,1,-2,0], '5077a1': [0,0,1,-7,6]}.items():
    E = pari.ellinit(a); N = int(pari.ellglobalred(E)[0]); w = int(pari.ellrootno(E))
    for d in range(-200, 201):
        if d in (0, 1) or not bool(pari.isfundamental(d)) or pari.gcd(d, N) != 1: continue
        wd = int(pari.ellrootno(pari.ellinit(pari.elltwist(E, d))))
        chi = int(pari.kronecker(d, -N)); cnt += 1
        if wd != chi*w: bad.append((lab, d, wd, chi*w))
out['twist_root_number'] = dict(checked=cnt, mismatches=bad)
print('twist root numbers: checked', cnt, 'pairs; mismatches', bad)
json.dump(out, open('consequences.json', 'w'), indent=1)
