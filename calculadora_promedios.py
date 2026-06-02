def ingresar_calificaciones():
    print("REGISTRO DE MATERIAS")
    print("Ingresa el nombre de las materias que estas cursando.")
    
    lista_de_materias = []
    lista_de_calificaciones = []
    
    print("--- INICIO DE REGISTRO DE CALIFICACIONES ---")
    
    while True:
        materia = input("\nIngresa el nombre de la materia: ").strip()
        
        if not materia:
            print("El nombre de la materia no puede estar vacío. Por favor, ingresa un nombre válido.")
            continue
        while True:
            try: 
                calificacion = float(input(f"Ingresa la calificación para '{materia}' (0-10): "))
                if 0 <= calificacion <= 10:
                    break
                else:
                    print("Por favor ingrese una calificación válida entre 0 y 10.")
            except ValueError:
                print("Entrada no válida. Por favor ingresa un número entre 0 y 10 (usa el punto para decimales).")
        
        lista_de_materias.append(materia)
        lista_de_calificaciones.append(calificacion)
        
        continuar = input("\n¿Deseas ingresar otra materia? (sí/no): ").strip().lower()
        if continuar.startswith('n'):
            break
    print("\n--- REGISTRO FINALIZADO ---")
    return lista_de_materias, lista_de_calificaciones
def calcular_promedio(calificaciones):
    if not calificaciones:
        return 0.0
    return sum(calificaciones) / len(calificaciones)


def determinar_estado(calificaciones, umbral=5.0):
    
    aprobadas = []
    reprobadas = []
    
    for idx in range(len(calificaciones)):
        if calificaciones[idx] >= umbral:
            aprobadas.append(idx)
        else:
            reprobadas.append(idx)
            
    return aprobadas, reprobadas


def encontrar_extremos(calificaciones):
    
    if not calificaciones:
        return None, None
        
    nota_mas_alta = max(calificaciones)
    nota_mas_baja = min(calificaciones)
    
  
    idx_max = calificaciones.index(nota_mas_alta)
    idx_min = calificaciones.index(nota_mas_baja)
    
    return idx_max, idx_min
def main():
    print("==================================================")
    materias, calificaciones = ingresar_calificaciones()
    
    if not materias:
        print("\n No se registró ninguna materia en el sistema.")
        print("Saliendo de la calculadora sin generar reportes.")
        return 
        
    promedio_general = calcular_promedio(calificaciones)
    indices_aprobadas, indices_reprobadas = determinar_estado(calificaciones, umbral=5.0)
    idx_mejor, idx_peor = encontrar_extremos(calificaciones)
    
    print("\n==================================================")
    print("           REPORTE FINAL DE RENDIMIENTO           ")
    print("==================================================")
    
    print("Calificaciones Registradas:")
    for i in range(len(materias)):
        print(f"   - {materias[i].upper()}: {calificaciones[i]:.1f}")
    print("-" * 50)
    
   
    print(f"Promedio General: {promedio_general:.2f}")
    print("-" * 50)
    
    # Materias aprobadas (usando los índices guardados)
    print(" Materias Aprobadas (Nota >= 5.0):")
    if indices_aprobadas:
        for idx in indices_aprobadas:
            print(f"   • {materias[idx]} ({calificaciones[idx]:.1f})")
    else:
        print("   • Ninguna materia aprobada.")
        
    # Materias reprobadas (usando los índices guardados)
    print("\n Materias Reprobadas (Nota < 5.0):")
    if indices_reprobadas:
        for idx in indices_reprobadas:
            print(f"   • {materias[idx]} ({calificaciones[idx]:.1f})")
    else:
        print("   • ¡Felicidades! No reprobaste ninguna materia.")
    print("-" * 50)
    
    # Extremos (Mejor y peor materia)
    print(f" Mejor Nota: {materias[idx_mejor].upper()} con {calificaciones[idx_mejor]:.1f}")
    print(f" Nota Más Baja: {materias[idx_peor].upper()} con {calificaciones[idx_peor]:.1f}")
    print("==================================================")
    
    
    print("\n ¡Programa ejecutado con éxito! Hasta pronto.")



if __name__ == "__main__":
    main()