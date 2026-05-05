
user = "Mary"
password = "Mitchi25"



for try1 in range(1,4):

   user2 = input("Escribe su usuario").strip()
   password2 = input("Escribe su cotraseña").strip()


   if user2 == user and password2 == password : 
       print("wELCOME")
       break
   else:
      link = 3- try1
      print("incorrect")

   if link > 0:
     print("Te quedan", link , "intentos")
   else:
     print("El acceso esta bloqueado")
  