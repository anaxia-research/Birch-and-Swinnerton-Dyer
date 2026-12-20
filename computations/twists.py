import cypari2, math, json, time
pari = cypari2.Pari(); pari.allocatemem(4*10**9); pari.set_real_precision(60)
curves = {'11a1': [0,-1,1,-10,-20], '37a1': [0,0,1,-1,0], '389a1': [0,1,1,-2,0], '5077a1': [0,0,1,-7,6]}
Ds = [1, -4, 5, -20]
rows = []
for lab, a in curves.items():
    E = pari.ellinit(a)
    tot_r = 0; tot_o = 0; tot_b = 0.0
    for D in Ds:
        F = E if D == 1 else pari.ellinit(pari.elltwist(E, D))
        F = pari.ellminimalmodel(F)
        N = int(pari.ellglobalred(F)[0])
        t = time.time()
        o = int(pari.ellanalyticrank(F)[0])
        rk = pari.ellrank(F)
        lo, hi = int(rk[0]), int(rk[1])
        b = 0.25*math.log(N) + math.sqrt(2*math.log(N)) + 1.3
        w = int(pari.ellrootno(F))
        rows.append(dict(curve=lab, D=D, N=N, order=o, rank_lo=lo, rank_hi=hi, root=w, bound=round(b, 3), sec=round(time.time()-t, 1)))
        tot_r += lo; tot_o += o; tot_b += b
        print(rows[-1], flush=True)
    print('TOTAL', lab, 'rank', tot_r, 'order', tot_o, 'bound', round(tot_b, 2), flush=True)
json.dump(rows, open('twists.json', 'w'), indent=1)
