import re

def analizador_lexico(expresion):
    # Definición de patrones según las reglas
    patrones = [
        ('NUMERO', r'\d+(\.\d+)?'),       # Entero o real con '.', sin signo
        ('OPERANDO', r'[a-zA-Z_]\w*'),    # No inicia con número, sin espacios
        ('OPERADOR', r'[\+\-\*/]'),       # Operadores matemáticos
        ('PAREN_IZQ', r'\('),             # Paréntesis izquierdo
        ('PAREN_DER', r'\)'),             # Paréntesis derecho
        ('ESPACIO', r'\s+'),              # Espacios en blanco (para ignorar)
    ]
    
    patron_compilado = re.compile('|'.join(f'(?P<{nombre}>{patron})' for nombre, patron in patrones))
    
    salida = []
    balance_parentesis = 0
    posicion = 0
    
    while posicion < len(expresion):
        coincidencia = patron_compilado.match(expresion, posicion)
        if coincidencia:
            tipo = coincidencia.lastgroup
            valor = coincidencia.group(tipo)
            
            if tipo != 'ESPACIO':
                if tipo == 'PAREN_IZQ':
                    balance_parentesis += 1
                elif tipo == 'PAREN_DER':
                    balance_parentesis -= 1
                salida.append(f"{tipo} {valor}")
                
            posicion = coincidencia.end()
        else:
            # Si no coincide con nada, es un error
            salida.append(f"ERROR {expresion[posicion]}")
            posicion += 1
            
    resultado_final = " ".join(salida)
    if balance_parentesis == 0:
        resultado_final += " PARÉNTESIS BALANCEADOS."
    else:
        resultado_final += " PARÉNTESIS NO BALANCEADOS."
        
    return resultado_final

# Ejemplo de prueba
# Nota: Según el ejemplo del PDF "12+3"(4)", parece haber un operador implícito o un error tipográfico.
# Evaluaremos una cadena bien formada: "12+3*(4)"
print(analizador_lexico("12+3*(4)"))