cp core.p tmp/p.p
inp=$(cat input)
echo "cnf(a,axiom, output = $inp)." >> tmp/p.p

f=$(readlink -f tmp/p.p)
a=$(cd ~/twee; stack build &>/dev/null; stack exec twee -- $f --max-cps 1000 |& awk -F'-> output' 'NF > 1 && $1 !~ /output/' | tail -n 1 | cut -d "-" -f 1);

cp core.py tmp/py.py
echo "a=$a"
echo

echo "handle(\"$a\")" >> tmp/py.py
python3 -B tmp/py.py
