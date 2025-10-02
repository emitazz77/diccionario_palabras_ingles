#creo un diccionario de traductor de palabras de ingles a esp

#diccionario...defino las claves valor

traductor= {"hello":"hola","love":"amor","country":"pais","get":"obtener","len":"longitud","return":"devolver","print":"imprimir"}

palabra= input('ingrese palabra en ingles  ')

traduccion= traductor.get(palabra, 'no encontrada.. intente nuevamente')

print(traduccion)
