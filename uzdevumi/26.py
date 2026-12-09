""" Karlis Junaks 9.12.2026 Spēles mērķis: pēc varoņa spēka un veiksmes izrēķināt cīņā iegūtos punktus, pēc formulas """

vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))

rezultats = (speks ** 3) * veiksme + 15

print(f" {vards} cīņā iegūst {rezultats: .1f} punktus!")
# Formulas jēga - Aprēķināt spēlētāja punktu skaitu ņēmot vērā gan uzbrukuma spēku, gan veiksmes koeficientu.
