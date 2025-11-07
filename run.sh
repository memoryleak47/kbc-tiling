cp core.p tmp/p.p
inp=$(cat input)

echo ==================
echo "input:"
echo ------------------
echo "$inp"
echo "cnf(a,axiom, output = $inp)." >> tmp/p.p
echo "cnf(a,axiom, aa != bb)." >> tmp/p.p

f=$(readlink -f tmp/p.p)
a=$(cd ~/twee; stack build &>/dev/null; stack exec twee -- $f --max-cps 1000 |& awk -F'-> output' 'NF > 1 && $1 !~ /output/' | tail -n 1 | cut -d "-" -f 1);

cp core.py tmp/py.py

echo
echo
echo ==================
echo "optimized:"
echo ------------------
echo "$a"

echo "handle(\"$a\")" >> tmp/py.py
b=$(python3 -B tmp/py.py)

echo
echo
echo ==================
echo "lowered:"
echo ------------------
echo "$b"

cp core.p tmp/tst.p
echo "cnf(a,axiom, lhs = $inp)." >> tmp/tst.p
echo "cnf(a,axiom, rhs = $b)." >> tmp/tst.p
echo "cnf(a,conjecture, lhs = rhs)." >> tmp/tst.p

echo
echo
echo ==================
echo "proof successful?"
echo ------------------
twee tmp/tst.p --max-cps 1000 | grep "rhs -> lhs"
