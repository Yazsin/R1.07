ventes = {"Dupont":14, "Hervy":19, "Geoffroy": 15, "Layec":221}
vendu = 0
for i in dict:
    vendu = ventes[i] + vendu
    print(vendu)