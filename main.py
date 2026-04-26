#print("""#
###1. ajouter un produit 
###2. suprimer le produit
###3. modifier les produit 
###4. afficher un produit
###5. chercher un produit 
###6. suprimer tout les produit
###7. quitter""")
#product_info = {}
#user_choice = input(">")
#if user_choice == "1":#
    ##product_name = input("entrer le nome du produit: ")
    ##price = input("entrer le prix de produit: ")
   ## quantity = input("entrer la quantité de produit en Kg:")
    ##all_info = product_name, price, quantity
  ##  print("le produit le ajouter completement ✓")
    ##product_info.update({"nom": product_name, "prix":price , "la quantité": quantity})
   ## print(product_info)

#2suprimer le produit

#user_choice2 = input(">")
#if user_choice2 == "2":#
   # removing = input("entrer le nom du produit que tu veux supprimer: ")
    #if removing in product_info.values():
   #     product_info.clear()
      #  print(product_info)
    #else:
        #print("le produit n'est pas disponible")
#else:
    #print("s'il vous plait entrer la valeur correct.")

#modifier une produit
#user_choice3 = input(">")
#if user_choice3 == "3":
# produit_modifier = input("entrer le nom du produit")
 #print(produit_modifier)
#if produit_modifier in product_info.values():
 #   quantity_M = int(input("entrer une nouvelle valeur: "))
 #   product_info["la quantité"]= quantity_M
 #   prix_M = int(input("enter une nouvelle valeur: "))
 #   product_info["prix"]= prix_M

#email = input("please enter your email: ")
#place_cara = email.index("@")
#sent_larf = len(email)
#print(f"the name is: {email[0:place_cara]}\nthe web is: {email[place_cara:sent_larf]} ")
import numpy as np
import matplotlib.pyplot as plt

# تعريف الدالة
def f(x):
    return (x**3 - 4*x**2 + 8*x - 4) / (x - 1)**2

# إنشاء نطاق قيم x (مع تجنب القيمة 1 لأنها غير معرفة)
x1 = np.linspace(-5, 0.9, 400)
x2 = np.linspace(1.1, 7, 400)

plt.figure(figsize=(10, 8))

# رسم المنحنى (الجزء الأيسر والأيمن)
plt.plot(x1, f(x1), 'b', label='$C_f$: $f(x)$')
plt.plot(x2, f(x2), 'b')

# رسم المقارب العمودي x = 1
plt.axvline(x=1, color='red', linestyle='--', label='Asymptote verticale: $x=1$')

# رسم المقارب المائل y = x - 2
x_asymptote = np.linspace(-5, 7, 100)
plt.plot(x_asymptote, x_asymptote - 2, 'g--', label='Asymptote oblique: $y=x-2$')

# تمييز نقطة الانعطاف A(0, -4)
plt.plot(0, -4, 'ro')
plt.annotate('Point d\'inflexion A(0, -4)', xy=(0, -4), xytext=(0.5, -6),
             arrowprops=dict(facecolor='black', shrink=0.05))

# إعدادات الرسم
plt.axhline(0, color='black', linewidth=1)
plt.axvline(0, color='black', linewidth=1)
plt.ylim(-15, 15)
plt.xlim(-5, 7)
plt.grid(True, linestyle=':', alpha=0.6)
plt.title('Représentation graphique de $f(x)$')
plt.legend()

plt.show()