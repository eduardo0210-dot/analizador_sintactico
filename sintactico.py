#analizador sintactico
#equipo los tilines
#lenguaje el que el que se pudo (python)
# libreria la que recomendo un video de youtube (PLY)
 
import ply.lex as lex
import ply.yacc as yacc

# Tokens
tokens = (
    'NUMBER',
    'PLUS',
    'MINUS',
    'TIMES',
    'DIVIDE',
    'LPAREN',
    'RPAREN'
)

# Expresiones regulares
t_PLUS = r'\+'
t_MINUS = r'-'
t_TIMES = r'\*'
t_DIVIDE = r'/'
t_LPAREN = r'\('
t_RPAREN = r'\)'

t_ignore = ' \t'

# Numeros
def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

# Error lexico
def t_error(t):
    print("Caracter no valido:", t.value[0])
    t.lexer.skip(1)

# Construccion del lexer
lexer = lex.lex()

# Precedencia
precedence = (
    ('left', 'PLUS', 'MINUS'),
    ('left', 'TIMES', 'DIVIDE'),
)

# Variables para codigo intermedio
contador = 0
codigo_intermedio = []

# Generar temporales
def nuevo_temporal():
    global contador
    contador += 1
    return "t" + str(contador)

# Reglas sintacticas
def p_expression_binop(p):
    '''
    expression : expression PLUS expression
               | expression MINUS expression
               | expression TIMES expression
               | expression DIVIDE expression
    '''

    temp = nuevo_temporal()

    codigo_intermedio.append(
        temp + " = " + str(p[1]) + " " + p[2] + " " + str(p[3])
    )

    p[0] = temp

# Numero
def p_expression_number(p):
    'expression : NUMBER'
    p[0] = p[1]

# Parentesis
def p_expression_parentheses(p):
    'expression : LPAREN expression RPAREN'
    p[0] = p[2]

# Error sintactico
def p_error(p):
    print("Error de sintaxis")

# Construccion del parser
parser = yacc.yacc()

# Codigo objeto sencillo
def generar_codigo_objeto():

    codigo_objeto = []

    for linea in codigo_intermedio:

        partes = linea.split()

        temp = partes[0]
        valor1 = partes[2]
        operador = partes[3]
        valor2 = partes[4]

        codigo_objeto.append("LOAD R1, " + valor1)

        if operador == '+':
            codigo_objeto.append("ADD R1, " + valor2)

        elif operador == '-':
            codigo_objeto.append("SUB R1, " + valor2)

        elif operador == '*':
            codigo_objeto.append("MUL R1, " + valor2)

        elif operador == '/':
            codigo_objeto.append("DIV R1, " + valor2)

        codigo_objeto.append("STORE " + temp + ", R1")

    return codigo_objeto

# Entrada
data = "3 + 4 * (2 - 1)"

print("Entrada:")
print(data)

# Analisis
resultado = parser.parse(data)

print("\nExpresion valida")

# Codigo intermedio
print("\nCodigo intermedio:")

for linea in codigo_intermedio:
    print(linea)

# Codigo objeto
print("\nCodigo objeto:")

objeto = generar_codigo_objeto()

for linea in objeto:
    print(linea)