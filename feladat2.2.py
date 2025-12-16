szavak = ['ajtó','tojás','Ottó','Tamás', 'tép','Tesla','alma','python']
tvel_kezdodok = []
for szo in szavak:
    if szo.startswith('t') or szo.startswith('T'):
        tvel_kezdodok.append(szo)
print(tvel_kezdodok)