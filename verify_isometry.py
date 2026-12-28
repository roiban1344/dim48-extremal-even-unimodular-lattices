"""Check that L* is isometric to the lattice L01-048 of Kubischta and Teixeira.
Usage: python3 verify_isometry.py path/to/L01-048.txt
The file is grams/048/L01-048.txt in github.com/Eric-Kubischta/extremal-lattices.
Checks P * Gram(L*) * P^t = Gram(L01-048) for the integer matrix P in isometry/.
Both Gram matrices have determinant 1, so P is unimodular.
"""
import hashlib
import json
import sys
from pathlib import Path

from verify import det, times, tr

if __name__=='__main__':
    here=Path(__file__).resolve().parent
    raw=Path(sys.argv[1]).read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='f263b66e027fad9c351fe30ab7d6923d1ced7fe74c3f727b1216a61e616cd0c6'
    kt=[list(map(int,v.split())) for v in raw.decode().splitlines() if v.strip()]
    gram=[list(map(int,v.split())) for v in (here/'gram/Lstar.txt').read_text().splitlines()]
    p=json.loads((here/'isometry/L01-048_to_Lstar.json').read_text())
    assert len(p)==48 and all(len(v)==48 and all(type(x)==int for x in v) for v in p)
    assert det(gram,True)==det(kt,True)==1
    assert times(times(p,gram),tr(p))==kt
    print('L01-048 is isometric to L*')
