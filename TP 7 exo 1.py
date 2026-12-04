from win32serviceutil import usage

ventes = {"Dupont":14, "Hervy":19, "Geoffroy": 15, "Layec":221}
vendu = 0
for i in ventes:
    vendu = ventes[i] + vendu
    print(vendu)

def meilleur_vendeur (ventes:{values,items}):
    maximum= max(ventes.values())