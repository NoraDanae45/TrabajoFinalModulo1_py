SGBEstudiantes = """
1. Registro de Estudiantes
2. Mostrar todos los estudiantes
3. Salir
"""
print(SGBEstudiantes)
estudiantes = []

opcion = 0

while opcion != 3:
    
    opcion = int(input("Seleccione la acción a realizar: "))
    if opcion == 1:
                   
        print("----- Registro de estudiantes -----")    
        nombre = (input("Ingrese nombre del estudiante: "))
        edad = int(input("Ingrese la edad del estudiante: "))
        if edad<0:
            print("ERROR, Ingrese un dato valido")
        
        nota1 = float(input("Ingrese nota 1 (0.0-5.0): "))
        if nota1 <0 or nota1 >5.0:
            print("ERROR, Ingrese un dato valido")
            nota1 = float(input("Ingrese nota 1 (0.0-5.0): "))
        nota2 = float(input("Ingrese nota 2(0.0-5.0): "))
        if nota2 <0 or nota2 >5.0:
            print("ERROR, Ingrese un dato valido")
            nota2 = float(input("Ingrese nota 2(0.0-5.0): "))
        nota3 = float(input("Ingrese nota 3(0.0-5.0): "))
        if nota3 <0 or nota3 >5.0:
            print("ERROR, Ingrese un dato valido")
            nota3 = float(input("Ingrese nota 3(0.0-5.0): "))
        promedio = (nota1+nota2+nota3)/3
        
    
        print("=== RESULTADO DEL ESTUDIANTE ===")
        
        print("Nombre del estudiante: ",nombre)
        print("Edad del estudiante: ",edad)
        print("Nota 1: ",nota1)
        print("Nota 2: ",nota2)
        print("Nota 3: ",nota3)
        print("Promedio del estudiante: ",promedio)
        if promedio <=3.4:
            print("Estado Academico: No Aprobado")
        elif promedio>=3.5:
            print("Estado Academico: Aprobado")

        estudiante = {"---Nombre: ": nombre, "---Edad: ": edad, "---Promedio: ": promedio}

        estudiantes.append(estudiante)
    
    
    elif opcion == 2:
        print("///- MOSTRAR TODOS LOS ESTUDIANTES -///")
        
        suma_promedios = 0
        
        for estudiante in estudiantes:
            print(estudiante)

            suma_promedios = suma_promedios + estudiante["---Promedio: "]
        
        total = len(estudiantes)
        print("Total de estudiantes registrados:", total)

        if total > 0:
            promedioGrupo = suma_promedios / total
            print("Promedio del grupo:", promedioGrupo)
    
    elif opcion == 3:
        print("Los Datos se han guardado correctamente")

        break
    else:
        print("Favor de seleccionar una opción del menú")
