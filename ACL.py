numero_acl = int(input("Numero de la ACL IPV4: "))
if (numero_acl >= 1 and numero_acl <= 99) or (numero_acl >= 1300 and numero_acl <= 1999):
    print("Es una ACL estándar")
elif (numero_acl >= 100 and numero_acl <= 199) or (numero_acl >= 2000 and numero_acl <= 2699):
    print("Es una ACL extendida")
else:
    print("El numero no corresponde a ningún tipo de ACL")
