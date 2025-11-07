f=$(readlink -f main.p)
a=$(cd ~/twee; stack build &>/dev/null; stack exec twee -- $f --max-cps 1000 |& grep "output$" | tail -n 1 | cut -d "-" -f 1);
echo 'from base import *' > p.py
echo "t = $a" >> p.py
python3 -B p.py
