def calcular_collatz(n):
    secuencia = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2  # Si n es par -> n = n/2
        else:
            n = 3 * n + 1 # Si n es impar -> n = 3n + 1
        secuencia.append(n)
    return secuencia

def verificar_intervalo_collatz(p, q):
    # Validar regla q >= 100p
    if q < 100 * p:
        return f"Error: No se cumple la regla q >= 100p para la demostración. p={p}, q={q}"
        
    print(f"Evaluando intervalo [{p}, {q}] (Esta operación podría tardar dependiendo del rango)...")
    
    # Solo mostramos los primeros ejemplos por consola para no saturar la salida
    for i in range(p, p + 5): 
        secuencia = calcular_collatz(i)
        print(f"n={i}: {' -> '.join(map(str, secuencia))}")
        
    print("...\n(Omitiendo salidas intermedias)\n...")
    
    # Verificación computacional silenciosa del resto
    for i in range(p + 5, q + 1):
        calcular_collatz(i)
        
    return "Demostrado..."

# Prueba (ejemplo con p=1 y q=100 para cumplir la regla)
print(verificar_intervalo_collatz(1, 100))