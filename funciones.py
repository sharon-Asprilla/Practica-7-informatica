# funciones.py
# Módulo de funciones para la Práctica 7 - Informática I

# ==========================================
# PARTE 1: ADMINISTRACIÓN DE ESTUDIANTES
# ==========================================

def cargar_datos_notas(nombre_archivo):
    """
    Lee el archivo de notas (CSV) y carga:
    - Lista de cursos (fila 1)
    - Lista de estudiantes (fila 2)
    - Matriz de notas (restantes filas)
    """
    cursos = []
    estudiantes = []
    notas = []
    
    archivo = open(nombre_archivo, 'r')
    lineas = archivo.readlines()
    archivo.close()
    
    if len(lineas) < 3:
        return cursos, estudiantes, notas

    # 1. Procesar la primera línea: Cursos
    linea_cursos = lineas[0].strip()
    curso_actual = ""
    for char in linea_cursos:
        if char == ",":
            cursos.append(curso_actual)
            curso_actual = ""
        else:
            curso_actual += char
    if curso_actual:
        cursos.append(curso_actual)

    # 2. Procesar la segunda línea: Estudiantes
    linea_estudiantes = lineas[1].strip()
    est_actual = ""
    for char in linea_estudiantes:
        if char == ",":
            estudiantes.append(int(est_actual))
            est_actual = ""
        else:
            est_actual += char
    if est_actual:
        estudiantes.append(int(est_actual))

    # 3. Procesar las líneas restantes: Matriz de Notas
    for i in range(2, len(lineas)):
        linea_nota = lineas[i].strip()
        if linea_nota == "":
            continue
        
        fila_notas = []
        nota_actual = ""
        for char in linea_nota:
            if char == ",":
                fila_notas.append(float(nota_actual))
                nota_actual = ""
            else:
                nota_actual += char
        if nota_actual:
            fila_notas.append(float(nota_actual))
            
        notas.append(fila_notas)
        
    return cursos, estudiantes, notas


def eliminar_estudiante(documento, estudiantes, notas):
    """Elimina un estudiante y su fila de notas correspondiente."""
    indice_encontrado = -1
    for i in range(len(estudiantes)):
        if estudiantes[i] == documento:
            indice_encontrado = i
            break
            
    if indice_encontrado != -1:
        estudiantes.pop(indice_encontrado)
        notas.pop(indice_encontrado)
        return True
    return False


def mayor_nota_estudiante(documento, estudiantes, cursos, notas):
    """Retorna la mayor nota de un estudiante y el código del curso respectivo."""
    indice_est = -1
    for i in range(len(estudiantes)):
        if estudiantes[i] == documento:
            indice_est = i
            break
            
    if indice_est == -1:
        return None, None
        
    fila_notas = notas[indice_est]
    max_nota = -999.0
    idx_curso = -1
    
    for j in range(len(fila_notas)):
        if fila_notas[j] != -1 and fila_notas[j] != -2:
            if fila_notas[j] > max_nota:
                max_nota = fila_notas[j]
                idx_curso = j
                
    if idx_curso != -1:
        return max_nota, cursos[idx_curso]
    return None, None


def calcular_promedio_estudiante(fila_notas):
    """Calcula el promedio ignorando -1 y -2."""
    suma = 0.0
    conteo = 0
    for nota in fila_notas:
        if nota != -1 and nota != -2:
            suma += nota
            conteo += 1
    if conteo > 0:
        return suma / conteo
    return 0.0


def ordenar_promedios_burbuja(estudiantes, notas):
    """Ordena e imprime los estudiantes por promedio usando INDEXACIÓN (Burbuja)."""
    n = len(estudiantes)
    indices = []
    promedios = []
    for i in range(n):
        indices.append(i)
        promedios.append(calcular_promedio_estudiante(notas[i]))
        
    for i in range(n):
        for j in range(0, n - i - 1):
            if promedios[indices[j]] < promedios[indices[j + 1]]:
                temporal = indices[j]
                indices[j] = indices[j + 1]
                indices[j + 1] = temporal
                
    print("\n--- ESTUDIANTES ORDENADOS POR PROMEDIO (MAYOR A MENOR) ---")
    for idx in indices:
        print(f"Documento: {estudiantes[idx]} | Promedio: {promedios[idx]:.2f}")


def contar_cursos_matriculados(fila_notas):
    """Cuenta cuántas materias cursó/matriculó el estudiante (excluye -2)."""
    conteo = 0
    for nota in fila_notas:
        if nota != -2:
            conteo += 1
    return conteo


def ordenar_cantidad_cursos_seleccion(estudiantes, notas):
    """Ordena e imprime los estudiantes por cantidad de cursos usando INDEXACIÓN (Selección)."""
    n = len(estudiantes)
    indices = []
    cantidades = []
    for i in range(n):
        indices.append(i)
        cantidades.append(contar_cursos_matriculados(notas[i]))
        
    for i in range(n):
        max_idx = i
        for j in range(i + 1, n):
            if cantidades[indices[j]] > cantidades[indices[max_idx]]:
                max_idx = j
        temporal = indices[i]
        indices[i] = indices[max_idx]
        indices[max_idx] = temporal
        
    print("\n--- ESTUDIANTES ORDENADOS POR CANTIDAD DE CURSOS ---")
    for idx in indices:
        print(f"Documento: {estudiantes[idx]} | Cursos Matriculados: {cantidades[idx]}")


# ==========================================
# PARTE 2: REGRESIÓN LINEAL Y PREDICCIÓN
# ==========================================

def cargar_historico_matriculas(nombre_archivo):
    """Lee el archivo CSV histórico y extrae los años (x) y estudiantes (y)."""
    anios = []
    matriculados = []
    
    archivo = open(nombre_archivo, 'r')
    lineas = archivo.readlines()
    archivo.close()
    
    # Ignoramos la primera línea (cabecera Año,Estudiantes)
    for i in range(1, len(lineas)):
        linea = lineas[i].strip()
        if linea == "":
            continue
            
        dato_anio = ""
        dato_mat = ""
        en_segundo_elemento = False
        for char in linea:
            if char == ",":
                en_segundo_elemento = True
            elif not en_segundo_elemento:
                dato_anio += char
            else:
                dato_mat += char
                
        anios.append(float(dato_anio))
        matriculados.append(float(dato_mat))
        
    return anios, matriculados


def calcular_regresion_lineal(lista_x, a, b):
    """Retorna una lista con las predicciones calculadas (ŷ) para cada año."""
    lista_y_estimada = []
    for x in lista_x:
        y_estimado = (a * x) + b
        lista_y_estimada.append(y_estimado)
    return lista_y_estimada


def calcular_error_mae(reales, estimados):
    """Calcula el Mean Absolute Error (MAE) de forma manual."""
    n = len(reales)
    suma_errores = 0.0
    for i in range(n):
        error = reales[i] - estimados[i]
        if error < 0:
            error = -error
        suma_errores += error
    return suma_errores / n