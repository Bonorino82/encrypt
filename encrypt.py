#inputValue es la primera variable que usará la función de encriptación. Quiero que el usuario escriba la palabra que quiera.
inputValue=(input("escribe aquí la palabra que quieres encriptar: "))

#lo siguiente que le quiero pedir al usuario es que seleccione un token de los que le propongo entre paréntesis. Creo una variable TOKENS para poder validar después que el usuario introduce uno de los tokens adecuados
TOKENS=["=", "*", "+", "#", "%", "/"]
token=input(f'elige uno de los siguientes tokens {TOKENS}')

#luego defino el diccionario con el que haré la encriptación. Para no complicarlo, solo cambiaré las vocales, a las que he asignado un número
keys={'a':'2','e':'6','i':'1','o':'0','u':'8'}
#creo una variable error para mostrar cada vez que se produzca uno 
error="No es posible encriptar la cadena. Verifique los parámetros de entrada"

#restricciónes: la longitud del token debe ser 1. Creo que una variable "largo_token", la inicializo a 0 y cuento los caracteres que escribe el usuario, si escribe más de uno, le muestra el error.
largo_token=0
for caracter in token:
    largo_token+=1
#creo otra restricción para que detecte un token en la cadena introducida por el usuario 
tokenstring = False
for caracter in inputValue:
    if caracter in TOKENS:
        tokenstring = True
#valido restricción de longitud (1)
if largo_token!=1:
    print(error)
#valido la restricción del token en la cadena a encriptar
elif tokenstring:
    print(error)
#la última restricción es que el token tiene que ser uno de los que se ofrecen.
elif token not in TOKENS:
    print(error)

else:
#defino la función "encrypt" que va a hacer la encriptación
    def encrypt(inputValue, keys, token):

#creo una variable "encrypted" hueca en la que ir cargando cada elemento de la cadena encriptada
        encrypted = ""

#este bucle for recorre los elementos de la varianle inputValue. En función de si (bluce if) el elemento de la cadena está en el diccionario o no, lo cargará en "encrypted" con el token delante y detras
#si es que sí, o solo el propio elemento si no está en el diccionario (consonantes)
        for letra in inputValue:
            if letra in keys:
                encrypted += token+keys[letra]+token
            else:
                encrypted += letra

#cierro la función
        return encrypted

#imprimo el resultado
    encriptada = encrypt(inputValue, keys, token)
    print(encriptada)
