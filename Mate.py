
class Matex:
  def __init__(self):
    self.pi = 3.14159265358979323846
    self.euler = 2.7182818284590452353

  # ========== Funciones Básicas ==========

  def potenciaEntera(self, b, x):
    """
    Calcula la potencia de una base real y exponente entero
    Variable dinámica: devuelve un entero o un real
    """
    if x == 0:
      return 1
    i = 0
    pot = 1
    while i < self.Absoluto(x):
      pot *= b
      i += 1
    if i < 0:
      return 1 / pot
    else:
      return pot
  
  def potenciaReal(self, b, x):
    """
    Calcula la potencia de bases y exponentes reales
    """
    if b == 0 and x == 0:
      raise ValueError("Indeterminación de tipo 0^0")
    elif b == 0 and x != 0:
      return 0
    elif b != 0 and x == 0:
      return 1
    elif b < 0:
      raise ValueError("No existe potencia real de una base negativa!")
    else:
      expo = x * self.ln(b)
      k = self.e(expo)
      if x < 0:
        return 1 / k
      else:
       return k
    
  def Factorial(self, x):
    """
    Calcula el factorial de un número entero positivo
    """
    if x > 0:
      fact = 1
      i = 1
      while i <= x:
        fact *= i
        i += 1
      return fact
    elif x == 0:
      return 1
    else:
      raise ValueError("No está definido el factorial de un número negativo")

  def DobleFactorial(self, x):
    """
    Calcula el factorial doble de cualquier número entero
    """
    if x < -1:
      raise ValueError("El factorial doble solo está definido para enteros >= -1")
    elif x == -1 or x == 0 or x == 1:
      return 1
    else: 
      fact = 1
      while x > 0:
        fact *= x
        x -= 2
      return fact

  def Absoluto(self, x):
    """
    Función Valor Absoluto de cualquier número real
    Devuelve el contrario de dicho número en caso de ser negativo
    """
    if x < 0:
      x = -x
    return x

  # ========== Funciones Irracionales ==========

  def Sqrt(self, x):
    """
    Resuelve la raíz cuadrada de cualquier número real positivo
    Utilizando la serie de Taylor alrededor de a = 1
    Se reduce el argumento para expandir el dominio a todos los reales positivos
    """
    if x > 0:
      # Reduccion de argumento
      k = 0
      y = x
      while y > 1.5:
        y = y / 4
        k += 1
      while y < 0.5:
        y = y * 4
        k -= 1

      # Serie de Taylor
      Sumatoria = 0.0
      Ea = 100.0
      n = 1
      while Ea > 1e-10 and n < 100:
        Vant = Sumatoria
        Sumatoria += (self.potenciaEntera(-1, n - 1) * self.DobleFactorial(2 * n - 3) * self.potenciaEntera(y - 1, n)) / (self.potenciaEntera(2, n) * self.Factorial(n))
        if Sumatoria !=0:
          Ea = self.Absoluto(100 * (Sumatoria - Vant) / Sumatoria)
        n += 1

      # Restaurar la escala
      raiz = 1 + Sumatoria
      if k > 0:
        raiz *= self.potenciaEntera(2, k)
      elif k < 0:
        raiz /= self.potenciaEntera(2, -k)
      return raiz
    elif x == 0:
      return 0
    else:
      raise ValueError("No existe raíz cuadrada de números negativos")

  # ========== Funciones Logarítmicas y Exponenciales ==========

  def Log_10(self, x):
    """
    Calcula log10(x) para x > 0
    Mediante la serie de Taylor
    Cambio de variable en funciones hiperbólicas t = (x - 1) / (x + 1)
    Devuelve un número real
    """
    if x == 1:
      return 0
    elif x > 0:
      t = (x - 1) / (x + 1)
      n = 0
      Sumatoria = 0.0
      Ea = 100.0
      while Ea > 1e-10 and n < 100:
        Vant = Sumatoria
        Sumatoria = Sumatoria + (self.potenciaEntera(t, 2*n + 1) / (2*n + 1))
        if n > 0:
          Ea = self.Absoluto(100 * ((Sumatoria - Vant) / Sumatoria))
        n += 1
      Sumatoria = Sumatoria * 2 * 0.4342944819
      return Sumatoria
    elif x == 0:
      raise ValueError("No está definido el logaritmo de 0")
    else:
      raise ValueError("No está definido el logaritmo de un número negativo")

  def ln(self, x):
    """
    Calcula el logaritmo natural de cualquier número real
    Mediante el desarrollo de la serie de Taylor
    Se reduce el argumento para ampliar el dominio a todos los reales
    Retorna un número real
    """
    if x <= 0:
      raise ValueError("No está definido el logaritmo de un número negativo!")
    
    # Reduccion de argumento
    k = 0
    y = x
    while y > 1.5:
      y /= self.euler
      k += 1
    while y < 0.5:
      y *= self.euler
      k -= 1

    # Serie de Taylor
    Sumatoria = 0.0
    Ea = 100.0
    n = 0
    t = (y - 1) / (y + 1)
    while Ea > 1e-10 and n < 100:
      Vant = Sumatoria
      Sumatoria += 2 * (self.potenciaEntera(t, 2 * n + 1) / (2 * n + 1))
      if n > 0 and Sumatoria != 0:
        Ea = self.Absoluto(100 * (Sumatoria - Vant) / Sumatoria)
      n += 1
    return Sumatoria + k
  
  def e(self, x):
    """
    Resuelve e^x para todo numero real
    """
    Sumatoria = 1.0
    termino = 1.0
    Ea = 100.0
    n = 1
    while Ea > 1e-10 and n < 100:
      Vant = Sumatoria
      termino = termino * x / n
      Sumatoria += termino
      Ea = self.Absoluto(100 * (Sumatoria - Vant) / Sumatoria)
      n += 1
    return Sumatoria

  # ========== Funciones Trigonométricas

  def Sen(self, x):
    """
    Calcula el seno de cualquier número real
    Utilizando la serie de Maclaurin
    Retorna un número real en radianes
    """
    if x != 0:
      x = (x + self.pi) % (2 * self.pi) - self.pi
      Sumatoria = 0.0
      n = 0
      Ea = 100.0
      while Ea > 1e-10 and n < 100:
        Vant = Sumatoria
        Sumatoria = Sumatoria + (self.potenciaEntera(-1, n) * self.potenciaEntera(x, 2 * n + 1) / self.Factorial(2 * n + 1))
        if n > 0:
          Ea = self.Absoluto(100 * (Sumatoria - Vant) / Sumatoria)
        n += 1
      return Sumatoria
    else:
      return 0.0

  def Cos(self, x):
    """
    Calcula el coseno de cualquier número real
    Utiliza la serie de Maclaurin
    Retorna un número real en radianes
    """
    x = (x + self.pi) % (2 * self.pi) - self.pi
    Sumatoria = 0.0
    n = 0
    Ea = 100.0
    while Ea> 1e-10 and n < 100:
      Vant = Sumatoria
      Sumatoria += (self.potenciaEntera(-1, n) * self.potenciaEntera(x, 2*n)) / self.Factorial(2*n)
      if n > 0:
        Ea = self.Absoluto(100 * (Sumatoria - Vant) / Sumatoria)
      n += 1
    return Sumatoria

  def Tg(self, x):
    """
    Calcula la tangente de cualquier número real
    Mediante identidad trigonométrica tg(x)=sen(x)/cos(x)
    Retorna un número real en radianes
    """
    try:
      return self.Sen(x) / self.Cos(x)
    except ZeroDivisionError:
      raise Exception("No existe tg(x); x = pi/2 + kpi, para k que pertenece a los enteros positivos")

  # ========== Funciones y Derivadas ==========

  def f(self, expr, x0):
    """
    Evalúa una función en un punto con multiplicación implícita.
    Soporta 2x, 2sin(x), 3(x+1), xcos(x), etc.
    """

    expr = expr.replace("^", "**")
    new_expr = ""
    numeros = "0123456789"
    funcs = ['sqrt', 'e', 'ln', 'log_10', 'sin', 'cos', 'tan']

    def es_numero(c):
      return c in numeros

    i = 0
    while i < len(expr):
      c = expr[i]
      func_encontrada = None
      for f_name in funcs:
        if expr[i:i+len(f_name)] == f_name:
          func_encontrada = f_name
          break
      if func_encontrada:
        if new_expr:
          prev = new_expr[-1]
          if es_numero(prev) or prev == 'x' or prev == ')':
            new_expr += "*"
        new_expr += func_encontrada
        i += len(func_encontrada)
        continue
      if new_expr:
        prev = new_expr[-1]
        if es_numero(prev) and (c == 'x' or c == '('):
          new_expr += "*"
        elif (prev == 'x' or prev == ')') and es_numero(c):
          new_expr += "*"
        elif prev == ')' and c == '(':
          new_expr += "*"
        elif prev == 'x' and c == '(':
          new_expr += "*"
        elif prev == ')' and c == 'x':
          new_expr += "*"
      new_expr += c
      i += 1

    functions = {
      'sqrt': self.Sqrt,
      'e': self.e,
      'ln': self.ln,
      'log_10': self.Log_10,
      'sin': self.Sen,
      'cos': self.Cos,
      'tan': self.Tg,
    }

    fx = {'x': x0, **functions}
    return eval(new_expr, {"__builtins__": None}, fx)


  def Prima(self, expr, x):
    """
    Calcula la primera derivada numérica central evaluada en un punto
    """
    h = 0.001
    x0 = x - h
    x2 = x + h

    f0 = self.f(expr, x0)
    f2 = self.f(expr, x2)

    deriv = (f2-f0) / (2 * h)
    return deriv

  def Segunda(self, expr, x):
    """
    Calcula la segunda derivada numérica central evaluada en un punto
    """
    h = 0.001
    x0 = x - h
    x2 = x + h

    f0 = self.f(expr, x0)
    f1 = self.f(expr, x)
    f2 = self.f(expr, x2)

    deriv = (f0 - 2 * f1 + f2) / (h ** 2)
    return deriv

  # ========== Métodos Numéricos ==========

  def Steffensen(self, expr, x0):
    raiz = x0
    n = 0
    err = 100.0
    while err > 1e-20 and n < 5000:
      f0 = self.f(expr, x0)
      f1 = self.f(expr, x0 + f0)
      den = f1 - f0

      if self.Absoluto(den) < 1e-30:
        return raiz
      
      Vant = raiz
      raiz = x0 - (f0**2 / den)
      if self.Absoluto(raiz) < 1e-30:
        err = self.Absoluto((raiz - Vant) / raiz) 
      else:
        err = self.Absoluto(raiz - Vant)
      err *= 100
      
      x0 = raiz
      n += 1
    return raiz

#mati = Matex()
#expr = input("Enter a function: ")
#x = float(input("Enter a real number: "))
#print(mati.f(expr, x))