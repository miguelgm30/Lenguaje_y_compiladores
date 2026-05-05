import re

def es_fen_valido(fen):
    # La notación FEN consta de 6 campos separados por espacios
    campos = fen.split(' ')
    if len(campos) != 6:
        return False
        
    posicion, turno, enroque, en_passant, medio_movimiento, movimiento_completo = campos
    
    # 1. Validar posición de las piezas (8 filas separadas por '/')
    filas = posicion.split('/')
    if len(filas) != 8:
        return False
    for fila in filas:
        suma_casillas = 0
        for char in fila:
            if char in 'pnbrqkPNBRQK':
                suma_casillas += 1
            elif char.isdigit():
                suma_casillas += int(char)
            else:
                return False
        if suma_casillas != 8:
            return False
            
    # 2. Validar turno ('w' o 'b')
    if turno not in ['w', 'b']: return False
    
    # 3. Validar disponibilidad de enroque
    if not re.fullmatch(r'-|[KQkq]{1,4}', enroque): return False
    
    # 4. Validar casilla de captura al paso (en passant)
    if not re.fullmatch(r'-|[a-h][36]', en_passant): return False
    
    # 5. Validar regla de los 50 movimientos (medio movimiento)
    if not medio_movimiento.isdigit(): return False
    
    # 6. Validar número de movimiento completo
    if not movimiento_completo.isdigit() or int(movimiento_completo) <= 0: return False
    
    return True

# Pruebas
fen_inicial = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
print(f"¿Es FEN válido?: {es_fen_valido(fen_inicial)}")