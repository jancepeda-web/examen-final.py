juegos = {

  'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],

  'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],

  'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],

  'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],

  'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],

  'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate']

}

inventario = {

  'G001': [9990, 7],

  'G002': [19990, 0],

  'G003': [42990, 3],

  'G004': [14990, 5],

  'G005': [17990, 9],

  'G006': [39990, 2]

}

def validar_codigo(cod):

  if not cod or cod.isspace():

    return False

  for clave in juegos.keys():

    if clave.upper() == cod.upper():

      return False

  return True



def validar_titulo(tit):

  return bool(tit and not tit.isspace())



def validar_plataforma(plat):

  return bool(plat and not plat.isspace())

def validar_genero(gen):

  return bool(gen and not gen.isspace())


def validar_clasificacion(clasi):

  return clasi in ['E', 'T', 'M']

def validar_multiplayer(mp):

  return mp.lower() in ['s', 'n']


def validar_editor(edit):

  return bool(edit and not edit.isspace())


def validar_precio(prec):

  try:

    val = int(prec)

    return val > 0

  except ValueError:

    return False



def validar_stock(stk):

  try:

    val = int(stk)

    return val >= 0

  except ValueError:

    return False


def stock_plataforma(plataforma):

  """

  Recibe la plataforma, busca coincidencias sin distinguir mayúsculas/minúsculas,

  acumula el stock del inventario y lo muestra por pantalla (IE 205, 207, 210).

  """

  total_stock = 0 
  for cod, datos in juegos.items():

    if datos[1].upper() == plataforma.upper():

      if cod in inventario:

        total_stock += inventario[cod][1] 

    print(f"El total de stock disponibles es: {total_stock}")


def busqueda_precio(p_min, p_max):

  """
  Recibe precio mínimo y máximo, filtra juegos con stock > 0 en dicho rango,

  los almacena en formato 'Titulo--Codigo' y los ordena alfabéticamente (IE 212, 213, 214, 221).

  """
  resultados = [] 

  for cod, datos_inv in inventario.items():

    precio = datos_inv[0]

    stock = datos_inv[1]

     
    if p_min <= precio <= p_max and stock > 0:

      if cod in juegos:

        titulo = juegos[cod][0]

        resultados.append(f"{titulo}--{cod}")

         
  if not resultados:

    print("No hay juegos en ese rango de precios.")

  else:

    resultados.sort() 

    print(f"Los juegos encontrados son: {resultados}")



def actualizar_precio(codigo, nuevo_precio):

  """

  Busca de forma insensible a mayúsculas. Si existe, actualiza el precio en el inventario

  y retorna True. Si no, retorna False (IE 227, 228, 230).

  """

  for clave in inventario.keys():

    if clave.upper() == codigo.upper():

      inventario[clave][0] = nuevo_precio 

      return True

  return False


def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):

  """

  Valida la inexistencia definitiva del código. Modifica los dos diccionarios relacionados

  guardando el código en mayúsculas para homogeneizar el sistema (IE 234, 242, 243).

  """

  for clave in juegos.keys():

    if clave.upper() == codigo.upper():

      return False

       
  mp_bool = True if multiplayer.lower() == 's' else False

  codigo_up = codigo.upper()

   
  juegos[codigo_up] = [titulo, plataforma, genero, clasificacion, mp_bool, editor]

  inventario[codigo_up] = [int(precio), int(stock)]

  return True



def eliminar_juego(codigo):

  """

  Busca el código de forma insensible a mayúsculas. Si lo encuentra, remueve el registro

  de ambos diccionarios y retorna True (IE 245, 248, 250).

  """

  clave_a_eliminar = None

  for clave in juegos.keys():

    if clave.upper() == codigo.upper():

      clave_a_eliminar = clave

      break

       

  if clave_a_eliminar:

    del juegos[clave_a_eliminar]

    if clave_a_eliminar in inventario:

      del inventario[clave_a_eliminar]

    return True

  return False


def main():

  while True:

    print("\n========== MENÚ PRINCIPAL ==========")

    print("1. Stock por plataforma")

    print("2. Búsqueda de juegos por rango de precio")

    print("3. Actualizar precio de juego")

    print("4. Agregar juego")

    print("5. Eliminar juego")

    print("6. Salir")

    print("=====================================")

     

    opcion = input("Ingrese opción: ").strip()

     
    if opcion == "1":

      plat = input("Ingrese plataforma a consultar: ")

      stock_plataforma(plat) 


    elif opcion == "2":

      while True:

        try:

          p_min_str = input("Ingrese precio mínimo: ")

          p_min = int(p_min_str)

          p_max_str = input("Ingrese precio máximo: ")

          p_max = int(p_max_str)

           
          if p_min >= 0 and p_max >= 0 and p_min <= p_max:

            busqueda_precio(p_min, p_max)

            break

          else:

            print("Debe ingresar valores enteros válidos (mínimo menor o igual al máximo).")

        except ValueError:

          print("Debe ingresar valores enteros")

           
    elif opcion == "3":

      while True:

        cod = input("Ingrese código del juego: ").strip()

        nuevo_p_str = input("Ingrese nuevo precio: ").strip()

         
        try:

          nuevo_p = int(nuevo_p_str)

          if nuevo_p > 0:

            exito = actualizar_precio(cod, nuevo_p)

            if exito:

              print("Precio actualizado") # Mensaje dictado por programa principal (IE 229)

            else:

              print("El código no existe") # Mensaje dictado por programa principal (IE 229)

          else:

            print("El precio debe ser un número entero mayor que cero.")

        except ValueError:

          print("El precio debe ser un número entero.")

         

        resp = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()

        if resp != 's':

          break

           
    elif opcion == "4":

      cod = input("Ingrese código del juego: ").strip()

      if not validar_codigo(cod):

        print("Error: Código vacío o ya existente.")

        continue 

      tit = input("Ingrese título: ").strip()

      if not validar_titulo(tit):

        print("Error: Título inválido.")

        continue

      plat = input("Ingrese plataforma: ").strip()

      if not validar_plataforma(plat):

        print("Error: Plataforma inválida.")

        continue

      gen = input("Ingrese género: ").strip()

      if not validar_genero(gen):

        print("Error: Género inválido.")

        continue

      clasi = input("Ingrese clasificación: ").strip()

      if not validar_clasificacion(clasi):

        print("Error: Clasificación debe ser 'E', 'T' o 'M'.")

        continue

      mp = input("¿Es multiplayer? (s/n): ").strip()

      if not validar_multiplayer(mp):

        print("Error: Debe responder 's' o 'n'.")

        continue

      edit = input("Ingrese editor: ").strip()

      if not validar_editor(edit):

        print("Error: Editor inválido.")

        continue

      prec = input("Ingrese precio: ").strip()

      if not validar_precio(prec):

        print("Error: Precio debe ser un entero mayor que cero.")

        continue

      stk = input("Ingrese stock: ").strip()

      if not validar_stock(stk):

        print("Error: Stock debe ser un entero mayor o igual a cero.")

        continue

      if agregar_juego(cod, tit, plat, gen, clasi, mp, edit, prec, stk):

        print("Juego agregado")

      else:

        print("El código ya existe")

    elif opcion == "5":

      cod = input("Ingrese código del juego: ").strip()

      if eliminar_juego(cod):

        print("Juego eliminado") 

      else:

        print("El código no existe") 

    elif opcion == "6":

      print("Programa finalizado.") 

      break

    else:

      print("Debe seleccionar una opción válida")


if __name__ == "__main__":

  main()