#módulos if/else/for
#numero= 8

#if numero % 2 == 0:
    #print ("el número es par")
#else:
    #print ("el número es impar") 


#### puertos de red  ####

puerto = 500000
if puerto > 1 and puerto < 65535:
    print ("el puerto es válido")
else:
    print ("el puerto es inválido")