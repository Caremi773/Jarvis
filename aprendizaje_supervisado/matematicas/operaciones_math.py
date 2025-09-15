from sympy import symbols, Eq, solve, diff, integrate, sympify, sin, cos, tan, log, ln, simplify, pretty
from sympy.parsing.sympy_parser import (
    standard_transformations, implicit_multiplication_application, parse_expr
)
from sympy.core.sympify import SympifyError
from aprendizaje_supervisado.matematicas.palabras import referencias_resultado, palabra_math
from core.voz import hablar

x, y, z = symbols('x y z')  # Variables por defecto
transformaciones = (standard_transformations + (implicit_multiplication_application,))

def reemplazar_referencias_por_resultado(comando, resultado_actual):
    if resultado_actual is None:
        return comando

    for referencia in referencias_resultado:
        if referencia in comando:
            comando = comando.replace(referencia, str(resultado_actual))
    return comando

def mostrar_pasos(expresion):
    try:
        simplificada = simplify(expresion)
        return f"Simplificada: {pretty(simplificada)}"
    except Exception:
        return None

def evaluar_expresion(expresion):
    try:
        # Definir las transformaciones para el parser como estándar y la multiplicación implícita
        transformationes = (standard_transformations + (implicit_multiplication_application,))
        expresion = expresion.replace("^", "**").strip()  # Reemplazar potencias y limpiar espacios
        
        # Parsear la expresión con las transformaciones
        expr = parse_expr(expresion, transformations=transformationes)
        
        # Evaluar la expresión
        resultado = expr.evalf()
        
        return resultado
    except SympifyError as e:
        hablar("No entendí bien la operación. ¿Puedes repetirla?")
        return None

def resolver_ecuacion(expresion):
    expresion = expresion.replace("^", "**").strip()  # Reemplazar potencias y limpiar espacios
    try:
        if "=" in expresion:
            izquierda, derecha = expresion.split("=")
            ecuacion = Eq(parse_expr(izquierda.strip(), transformations=transformaciones),
                          parse_expr(derecha.strip(), transformations=transformaciones))
            soluciones = solve(ecuacion)
            return soluciones
        else:
            hablar("Por favor, incluye un signo igual '=' para indicar la ecuación.")
            return None
    except Exception:
        hablar("No pude resolver la ecuación.")
        return None

def derivar_expresion(expresion):
    expresion = expresion.replace("^", "**").strip()  # Reemplazar potencias y limpiar espacios
    try:
        expr = parse_expr(expresion, transformations=transformaciones)
        derivada = diff(expr, x)
        return derivada
    except Exception:
        return None

def integrar_expresion(expresion):
    expresion = expresion.replace("^", "**").strip()  # Reemplazar potencias y limpiar espacios
    try:
        expr = parse_expr(expresion, transformations=transformaciones)
        integral = integrate(expr, x)
        return integral
    except Exception:
        return None

def modo_calculadora():
    hablar("Entrando en modo calculadora. Puedes decir 'terminar' para salir.")
    resultado_actual = None

    while True:
        comando = input("Escribe la operación: ").lower()
        
        if comando in ["terminar", "salir", "eso es todo"]:
            hablar("Saliendo del modo calculadora.")
            break

        # Reemplazar referencias al resultado anterior (si se usan)
        for palabra in referencias_resultado:
            if palabra in comando and resultado_actual is not None:
                comando = comando.replace(palabra, str(resultado_actual))

        respuesta = comandos_math(comando)

        # Captura del nuevo resultado (si lo devuelve)
        if respuesta and "Resultado" in respuesta or "Soluciones" in respuesta or "Derivada" in respuesta or "Integral" in respuesta:
            resultado_actual = respuesta.split(":")[-1].strip()  # guardar el valor para usar luego


def comandos_math(comando):
    comando = comando.lower()

    if "modo calculadora" in comando:
        modo_calculadora()
        return "Modo calculadora activado."
        
    if "deriva" in comando or "derivada" in comando:
        expresion = comando.replace("deriva", "").replace("derivada de", "").strip()
        derivada = derivar_expresion(expresion)
        if derivada:
            print("La derivada es: {derivada}")
            hablar(f"La derivada es: {derivada}")
            return f"Derivada: {derivada}"

    if "integra" in comando or "integral de" in comando:
        expresion = comando.replace("integra", "").replace("integral de", "").strip()
        integral = integrar_expresion(expresion)
        if integral:
            print("La integral es: {integral}")
            hablar(f"La integral es: {integral}")
            return f"Integral: {integral}"
    
    if "=" in comando:
        resultado = resolver_ecuacion(comando)
        print("La solución es: {resultado}")
        hablar(f"La solución es: {resultado}")
        return

    if any(func in comando for func in ["sin", "cos", "tan", "log", "ln"]):
        resultado = evaluar_expresion(comando)
        if resultado is not None:
            pasos = mostrar_pasos(comando)
            hablar(f"El resultado es: {resultado}")
            if pasos:
                hablar(pasos)
            return f"Resultado: {resultado}"
        
    if any(op in comando for op in "+-*/^()") or "raíz" in comando or "elevado" in comando:
        comando = comando.replace("elevado a", "**").replace("raíz de", "sqrt").strip()
        resultado = evaluar_expresion(comando)
        if resultado is not None:
            hablar(f"El resultado es: {resultado}")
            return f"Resultado: {resultado}"
    
    if "muestra los pasos" in comando or "simplifica" in comando:
        expresion = comando.replace("muestra los pasos de", "").replace("simplifica", "").strip()
        resultado = mostrar_pasos(expresion)
        hablar(f"Los pasos simplificados son: {resultado}")
        return
    
    else:
        resultado = evaluar_expresion(comando)
        if resultado is not None:
            pasos = mostrar_pasos(comando)
            hablar(f"El resultado es: {resultado}")
            if pasos:
                hablar(pasos)
            return f"Resultado: {resultado}"
    
    hablar("No pude resolver la operación.")
    return None