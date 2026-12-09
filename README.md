# DiscreteLab 1.0

DiscreteLab es una aplicación educativa de Matemáticas Discretas hecha con Python y Streamlit. Permite consultar tablas de verdad, operar con conjuntos y calcular con enteros en distintas bases. Los cálculos se realizan en el equipo donde corre la aplicación.

## Ejecutar en local

Abre una terminal en la carpeta del proyecto. Si ya tienes el entorno virtual creado y las dependencias instaladas, activa el entorno y ejecuta `python -m streamlit run app.py`.

**Windows con PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

**Linux o macOS**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py
```

Abre la dirección que muestra la terminal. El puerto predeterminado es `8501`. En Windows se utiliza el intérprete del entorno virtual directamente, así que se puede ejecutar el comando desde PowerShell sin activar el entorno.

Se verificó la aplicación con Python 3.12 y Streamlit 1.68.0. El código utiliza Streamlit para los controles y pandas para preparar la tabla de verdad. Las operaciones matemáticas emplean la biblioteca estándar de Python.

## Estructura del código

| Archivo | Responsabilidad |
| --- | --- |
| `app.py` | Centra el contenido y muestra Inicio o el módulo seleccionado en el menú superior. |
| `modulos/logica.py` | Analiza expresiones y genera, evalúa y clasifica tablas de verdad. |
| `modulos/conjuntos.py` | Lee conjuntos, ejecuta sus operaciones y determina la inclusión. |
| `modulos/sistemas.py` | Valida enteros, calcula en Python y formatea el resultado en cada base. |
| `modulos/simbolos.py` | Muestra los símbolos con el botón de copia nativo de Streamlit. |
| `.streamlit/config.toml` | Define los colores y los bordes del tema oscuro mediante opciones nativas de Streamlit. |
| `requirements.txt` | Registra las versiones de las dependencias del entorno. |

Cada módulo expone `mostrar()` para dibujar sus controles y manejar los errores esperados de entrada. Las funciones que realizan cálculos se pueden llamar directamente desde Python. Streamlit vuelve a ejecutar la aplicación al confirmar una entrada o cambiar un selector. `st.session_state["pagina"]` permite que los botones de Inicio actualicen la misma selección que usa el menú superior.

En **Lógica**, **Conjuntos** y el modo **Aritmética** de **Sistemas**, abre **Símbolos para copiar** y pulsa el icono junto al símbolo que quieras usar. Por ejemplo, puedes copiar `∧` y pegarlo en el campo de **Expresión compuesta**.

## Lógica proposicional

En **Operador básico**, la negación usa `P`. Cada operador binario usa `P` y `Q`. `tabla_verdad()` genera las 2ⁿ asignaciones con `itertools.product`, donde n es el número de variables. La primera fila asigna verdadero a todas las variables. `evaluar()` aplica las operaciones a los valores de cada fila y registra las subexpresiones en orden de cálculo. La última columna contiene el resultado de la expresión completa.

`clasificar()` recorre los resultados. Si todos son verdaderos, devuelve **Tautología**. Si todos son falsos, devuelve **Contradicción**. Cuando se presentan ambos valores, devuelve **Contingencia**.

En **Expresión compuesta**, `analizar_expresion()` lee de izquierda a derecha y construye un árbol con tuplas. Una variable es una hoja y cada operación guarda sus operandos como ramas. El analizador acepta letras de `A` a `Z`, distingue hasta cuatro variables y normaliza las minúsculas. Acepta paréntesis, ignora espacios y admite hasta 160 caracteres. La evaluación aplica únicamente las funciones asociadas a los operadores de la tabla.

| Prioridad | Operación | Símbolo | Alternativa de teclado |
| --- | --- | --- | --- |
| 1, más alta | Negación | `¬` | `!` |
| 2 | Conjunción | `∧` | `&` |
| 3 | Disyunción exclusiva | `⊕` | `^` |
| 4 | Disyunción | `∨` | `\|` |
| 5 | Implicación | `→` | `->` |
| 6, más baja | Bicondicional | `↔` | `<->` |

Los paréntesis determinan qué se evalúa primero. A igual prioridad, la implicación agrupa de derecha a izquierda y los demás operadores binarios agrupan de izquierda a derecha. Con `(P ∧ Q) → R` aparecen ocho filas y una columna intermedia para `P ∧ Q`.

## Teoría de conjuntos

`leer_conjunto()` divide el texto por comas, recorta los espacios de los extremos y almacena los elementos en un `set`. Así se eliminan los duplicados y una entrada vacía representa el conjunto vacío. Los elementos son cadenas sensibles a mayúsculas. Por ejemplo, `A`, `a`, `01` y `1` representan cuatro elementos distintos.

`calcular()` usa los operadores de Python `|`, `&`, `-` y `^` para unión, intersección, diferencia y diferencia simétrica. Para un complemento, primero comprueba que el conjunto elegido esté contenido en `U` mediante `<=`, y luego calcula la diferencia. La interfaz usa `len()` para las cardinalidades y `<=` para mostrar las dos relaciones de subconjunto. `formatear_conjunto()` ordena los elementos al imprimirlos y representa un resultado vacío con `∅`.

## Sistemas numéricos

`leer_entero()` acepta un signo inicial opcional (`+`, `-` o `−`), espacios en los extremos y los dígitos correspondientes a la base seleccionada. En hexadecimal acepta mayúsculas y minúsculas. Los números se escriben directamente, como `FF` o `1011`. Cada entrada admite hasta 1000 caracteres para que incluso el producto de los operandos pueda mostrarse dentro del límite normal de conversión a decimal de Python.

La conversión utiliza `int(texto, base)`. `calcular()` opera con enteros de Python y `formatear_entero()` utiliza `format()` para mostrar el resultado en las bases 2, 8, 10 y 16. Para dividir, `divmod(a, b)` devuelve dos enteros que satisfacen `a = b × cociente + residuo`. Si el residuo es distinto de cero, tiene el signo de `b`. Por ejemplo, en base decimal, `7 ÷ (-3)` produce cociente `-3` y residuo `-2`.

### Flujo de una operación aritmética

```mermaid
flowchart TD
    A["Leer operandos, bases y operador"] --> B{"¿Son válidos los operandos?"}
    B -- "No" --> E["Mostrar el error y permitir corregir la entrada"]
    B -- "Sí" --> C{"¿Es una división entre cero?"}
    C -- "Sí" --> E
    C -- "No" --> D["Calcular con enteros"]
    D --> F["Mostrar el resultado en la base elegida"]
```

## Comprobaciones de referencia

Los módulos abren con ejemplos que se pueden modificar directamente. Para comprobar que la aplicación responde a cambios y errores, utiliza estos casos desde la interfaz.

| Módulo | Entrada y operación | Resultado esperado |
| --- | --- | --- |
| Lógica | `P → Q` | Cuatro filas. Solo `P = V`, `Q = F` da falso. |
| Lógica | `P ∨ ¬P` y `P ∧ ¬P` | Tautología y contradicción, respectivamente. |
| Lógica | `(P ∧ Q` | Error de paréntesis de cierre. |
| Conjuntos | A = `1, 2, 3`, B = `3, 4, 5`, diferencia simétrica | `{1, 2, 4, 5}` con cardinalidad 4. |
| Conjuntos | A = `a, a, b`, U = `a, b, c`, complemento de A | `{c}` con cardinalidad 1. Si U se cambia a `a, c`, aparece un error. |
| Conjuntos | Dejar A vacío y elegir intersección | `∅` con cardinalidad 0 y A como subconjunto de B. |
| Sistemas | `1011` en base 2 | `1011` binario, `13` octal, `11` decimal y `B` hexadecimal. |
| Sistemas | `A` en base 16 más `101` en base 2, salida en base 16 | `F`. |
| Sistemas | `7` dividido entre `3`, ambos en base 10 | Cociente `2` y residuo `1`. |
| Sistemas | `102` en base 2 o dividir entre cero | Mensaje de validación que permite corregir el dato. |
