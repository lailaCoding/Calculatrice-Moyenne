# Projet dyal Laila f HEEC Marrakech
print("=== Calculatrice de Moyenne ===")

note1 = float(input("Dakhli l note 1: "))
note2 = float(input("Dakhli l note 2: "))
note3 = float(input("Dakhli l note 3: "))

moyenne = (note1 + note2 + note3) / 3
print(f"Lmo3addal dyalk howa: {moyenne}")

if moyenne >= 10:
    print("Mabrouk, naj7ti!")
else:
    print("Zidi chwiya d l khedma l3am jay")
