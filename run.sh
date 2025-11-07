f=$(readlink -f main.p)
(cd ~/twee; stack build; stack exec twee -- $f $*)
