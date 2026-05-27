# main.py
# Programa principal - Menú de control interactivo

import funciones
from plots import plot_data  # Integración directa de tu archivo plots.py

def menu():
    cursos = []
    estudiantes = []
    notas = []
    
    # Parámetros optimizados por tanteo para hist_matriculados.csv
    A_TANTEO = 2.01
    B_TANTEO = -3970.0

    while True:
        print("\n=========================================")
        print("          MENÚ PRINCIPAL       ")
        print("=========================================")
        print("1. Cargar datos desde archivo (Notas)")
        print("2. Eliminar estudiante")
        print("3. Mayor nota de estudiante")
        print("4. Ordenar promedios estudiantes (Burbuja)")
        print("5. Ordenar estudiantes por cantidad de cursos (Selección)")
        print("6. Predecir estudiantes matriculados (Regresión Lineal)")
        print("7. Salir")
        print("=========================================")
        
        opcion = input("Seleccione una opción (1-7): ")
        
        if opcion == "1":
            cursos, estudiantes, notas = funciones.cargar_datos_notas("notas_estudiantes.csv")
            if estudiantes:
                print(f"\n[Éxito] Se cargaron {len(cursos)} cursos y {len(estudiantes)} estudiantes.")
            else:
                print("\n[Error] No se pudieron cargar los datos.")
                
        elif opcion == "2":
            if not estudiantes:
                print("\n[Aviso] Primero debe cargar los datos en la opción 1.")
                continue
            doc = int(input("Ingrese el documento del estudiante a eliminar: "))
            eliminado = funciones.eliminar_estudiante(doc, estudiantes, notas)
            if eliminado:
                print(f"\n[Éxito] Estudiante {doc} eliminado correctamente.")
            else:
                print("\n[Error] El estudiante no fue encontrado.")
                
        elif opcion == "3":
            if not estudiantes:
                print("\n[Aviso] Primero debe cargar los datos.")
                continue
            doc = int(input("Ingrese el documento del estudiante: "))
            nota, curso = funciones.mayor_nota_estudiante(doc, estudiantes, cursos, notas)
            if nota is not None:
                print(f"\nLa mayor nota de {doc} fue {nota} en el curso {curso}.")
            else:
                print("\nEstudiante no encontrado o sin notas válidas.")
                
        elif opcion == "4":
            if not estudiantes:
                print("\n[Aviso] Primero debe cargar los datos.")
                continue
            funciones.ordenar_promedios_burbuja(estudiantes, notas)
            
        elif opcion == "5":
            if not estudiantes:
                print("\n[Aviso] Primero debe cargar los datos.")
                continue
            funciones.ordenar_cantidad_cursos_seleccion(estudiantes, notas)
        elif opcion == "6":
            # 1. Cargar los datos históricos
            anios, reales = funciones.cargar_historico_matriculas("hist_matriculados.csv")
            
            # 2. Calcular los estimados históricos
            estimados = funciones.calcular_regresion_lineal(anios, A_TANTEO, B_TANTEO)
            mae = funciones.calcular_error_mae(reales, estimados)
            
            print(f"\n--- CONFIGURACIÓN DE MODELO ---")
            print(f"Parámetro a (tanteo): {A_TANTEO}")
            print(f"Parámetro b (tanteo): {B_TANTEO}")
            print(f"Error Absoluto Medio (MAE): {mae:.2f} estudiantes.")
            
            # 3. Pedir el año futuro y calcular predicción
            anio_futuro = float(input("\nIngrese el año futuro a predecir: "))
            prediccion = (A_TANTEO * anio_futuro) + B_TANTEO
            if prediccion < 0: 
                prediccion = 0.0
                
            print(f"\n>> Predicción para el año {int(anio_futuro)}: {int(prediccion)} estudiantes matriculados.")
            
            # ==========================================================
            # ¡AQUÍ ESTÁ EL CAMBIO! 
            # Le pasamos solo los 3 argumentos que tu archivo plots.py espera:
            # ==========================================================
            plot_data(anios, reales, estimados)
            
            print("[Gráfica procesada con plots.py con éxito]")
            
            # 4. Llamar a la función del archivo del profesor para graficar
            # Le pasamos: años reales, matrículas reales, la lista estimada, el año futuro y su predicción
            plot_data(anios, reales, estimados, anio_futuro, prediccion)
            print("[Gráfica procesada con plots.py con éxito]")
            
        elif opcion == "7":
            print("\n¡Hasta luego! Éxitos en tu laboratorio.")
            break
        else:
            print("\nOpción inválida. Intente de nuevo.")

if __name__ == "__main__":
    menu()