# Notas técnicas de los proyectos

[Volver al portafolio](../README.md) · [English version](PROJECTS.en.md)

Los ejemplos de esta página se basan en la lectura del código fuente. No constituyen resultados de pruebas automatizadas o de una ejecución independiente.

## 1. Cálculo y manipulación de datos

| Programa | Funcionamiento | Posible mejora |
|---|---|---|
| Calculadora | Recibe dos números y un operador, realiza la operación y redondea a tres decimales. | Manejar división por cero y entradas no numéricas. |
| Conversor de masa | Convierte kg a lb y viceversa con el factor 2.20462. | Rechazar unidades o cantidades inválidas y separar el cálculo de la interfaz. |
| Conversor de temperatura | Aplica las relaciones entre Celsius y Fahrenheit, con dos decimales. | Añadir Kelvin y validar el rango físico. |
| Analizador de correo | Divide una dirección por el carácter `@` para obtener usuario y dominio. | Gestionar entradas sin separador y otros formatos inválidos. |
| Interés compuesto | Valida principal positivo, tasa no negativa y plazo positivo; aplica capitalización anual. | Permitir otras frecuencias de capitalización y gestionar entradas no numéricas. |
| Cuenta regresiva | Descompone segundos en días, horas, minutos y segundos; espera un segundo por iteración. | Gestionar entradas negativas y medir tiempos reales para reducir deriva. |

**Ejemplos de uso:**

- Calculadora: `+`, `7` y `5` producen `12.0`.
- Conversor de masa: `1` kg equivale aproximadamente a `2.2` lb.
- Temperatura: `0` °C equivale a `32.0` °F.
- Interés compuesto: 1000 unidades monetarias al 5% durante dos años equivalen a 1102.50, con capitalización anual.

## 2. Aplicaciones interactivas

### Lista de compras

[Ver código](../Python/Project_7_mercado_list/list.py)

Registra artículos, precios y cantidades. Usa listas paralelas y `zip` para calcular los subtotales y el importe acumulado.

Una mejora natural sería reemplazar las listas paralelas por una estructura que mantenga cada artículo y sus datos juntos, usar aritmética decimal para evitar errores de redondeo monetario y validar entradas.

### Quiz de física

[Ver código](../Python/Project_8_preguntados/quiz.py)

Ejercicio interactivo de cinco preguntas sobre trabajo, energía y fuerzas. Guarda las respuestas, compara con una clave definida y muestra la puntuación porcentual.

La siguiente etapa podría separar los datos de las preguntas de la lógica del juego, validar opciones y revisar científicamente el contenido del cuestionario antes de utilizarlo en una evaluación.

### Prototipo de punto de venta

[Ver código](../Python/Project_9_menu_for_larah/concession_program.py)

Un menú representado por un diccionario permite consultar precios, acumular artículos en un carrito y mostrar un resumen de compra. Es un ejercicio inicial de lógica de caja en consola, no un sistema de gestión de ventas en producción.

Ideas de evolución: cantidades por artículo, eliminación de productos, persistencia de transacciones, aritmética decimal y validaciones.

## 3. Juegos y algoritmos

| Programa | Funcionamiento | Posible mejora |
|---|---|---|
| [Adivinar números](../Python/Project_10_numguesser/guessing_numeros.py) | Genera un número de 1 a 1000, da pistas y cuenta intentos. | Distinguir intentos fuera de rango y permitir dificultad configurable. |
| [Piedra, papel o tijera](../Python/Project_11_piedra_papel_tijera/yankenpo.py) | El usuario compite con una selección aleatoria y puede volver a jugar. | Registrar resultados y calcular frecuencias de victoria, derrota y empate. |
| [Simulador de dados](../Python/Project_12_boardgame_time/monopoly.py) | Lanza una cantidad indicada de dados; representa cada cara junto a las demás y suma el resultado. | Validar el número de dados y añadir un análisis de distribución en muchas tiradas. |
| [Sustitución de caracteres](../Python/Project_13_secrets/secrets.py) | Permuta un alfabeto y sustituye caracteres; invierte la transformación con la misma clave en la sesión. | Usar únicamente textos de ejemplo; gestionar caracteres no admitidos y separar las operaciones. |

**Nota de seguridad:** el ejercicio de sustitución no proporciona seguridad criptográfica. Usa un generador pseudoaleatorio convencional, imprime el texto original y no persiste la clave. No debe utilizarse para contraseñas, datos personales ni secretos reales.

## 4. Próximos pasos

- Separar cálculos y lógica de la entrada/salida para facilitar las pruebas.
- Validar los datos de entrada y capturar errores previsibles.
- Incorporar pruebas unitarias para cálculos deterministas.
- Mantener las funciones y estructuras sencillas, con nombres descriptivos.
- Añadir documentación de decisiones y resultados a medida que los proyectos evolucionen.

Estas son oportunidades de mejora, no funcionalidades ya implementadas. El código original conserva su estilo y personalidad.
