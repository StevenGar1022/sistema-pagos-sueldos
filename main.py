#Sistema de pagos de sueldos 
#variables con las rutas de los archivos
ruta = "sueldos.txt"
#variable con el nombre del nuevo archivo donde se guardara el reporte actualizado
new = "reporte_actualizado.txt"

#manejo de excepciones bloque try y except
try:
    archivo = open(ruta, "r")
    new_file = open(new, "w")
except:
    print(f"Error al abrir el archivo {ruta} o error al abrir el nuevo archivo {new}")
else: 
    sueldos = archivo.readlines()
    #creamos un bucle parar recorrer cada linea del archivo
    for sueldo in sueldos:
        partes = sueldo.strip().split("-")#divide la linea usando guion como separador
        #Verificamos 
        if len(partes) == 3:
            #obtenemos el id del empleado y el sueldo y horas extras
            id_empleado = partes[0].strip()
            sueldo_empleado = partes[1].strip()
            horas_extras = partes[2].strip()
            #calcular pago total 1 hora extra equivale al 5% del sueldo base.
            pago_total = float(sueldo_empleado) + (float(horas_extras) * (float(sueldo_empleado) * 0.05))
            print(f"Empleado ID_ {id_empleado} -> Pago Total: {pago_total}")
            #Generamos reporte actualizado con los nuevos calculos obtenidos
            new_file.write(f"{id_empleado} ---> Pago Total: {pago_total}\n")
            #Imprimimos si el script fue un exito 
    print(f"Reporte generado exitosamente en {new}")
#cerramos los archivos
archivo.close()
new_file.close()

