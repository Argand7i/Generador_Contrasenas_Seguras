# Generador Seguro de Contraseñas

**Autor e integrante:** Javier Sebastián Balseca Zurita  
**Universidad:** Universidad Internacional del Ecuador (UIDE)  
**Asignatura:** Lógica de Programación  
**Fecha:** 12 de diciembre de 2026

## Objetivo del sistema

Desarrollar en Python un programa de consola que genere contraseñas aleatorias según los criterios elegidos por el usuario, aplicando validaciones de entrada y mecanismos de aleatoriedad criptográficamente segura.

## Introducción y descripción del problema

Las contraseñas son uno de los mecanismos más utilizados para proteger el acceso a cuentas y servicios digitales. Sin embargo, al crearlas manualmente es habitual utilizar patrones predecibles, palabras conocidas o combinaciones repetidas. Este proyecto propone una herramienta sencilla que permite generar contraseñas con parámetros configurables, sin depender de la elección manual de cada carácter.

## Funcionalidades

- Solicitar una longitud de entre **12 y 64 caracteres**, con validación y repetición de entradas incorrectas.
- Permitir elegir letras mayúsculas, minúsculas, números y símbolos.
- Verificar que se seleccione al menos un grupo de caracteres.
- Garantizar al menos un carácter de cada grupo seleccionado.
- Generar caracteres mediante el módulo **`secrets`** de Python.
- Mezclar su orden utilizando el algoritmo **Fisher–Yates**, con selección criptográficamente segura.
- Mostrar la contraseña obtenida en la consola.
- Repetir la selección de categorías si ninguna fue elegida.
- Generar varias contraseñas en una misma sesión, hasta que el usuario decida salir.

## Relación con los contenidos de la asignatura

El desarrollo permitió aplicar conceptos de **lógica de programación**, como variables, tipos de datos, entradas y salidas, operadores lógicos, estructuras condicionales (`if`), ciclos (`while` y `for`), funciones, listas, validación de datos y manejo de valores de retorno. Los diagramas de flujo representan visualmente las decisiones y repeticiones implementadas en el código.

## Explicación del sistema desarrollado

El archivo **`main.py`** contiene cuatro funciones principales:

1. **`solicitar_longitud()`**: recibe y valida una longitud entre 12 y 64.
2. **`solicitar_si_no(pregunta)`**: obtiene la selección de cada categoría de caracteres.
3. **`validar_configuracion(...)`**: comprueba que los parámetros sean admisibles.
4. **`generar_contrasena(...)`**: construye la contraseña, garantiza las categorías elegidas y mezcla sus caracteres.

La función **`main()`** coordina estas operaciones y muestra el resultado. El programa utiliza únicamente módulos incluidos en la biblioteca estándar de Python.

### Ejecución

Con **Python 3** instalado, abrir una terminal en la carpeta del proyecto y ejecutar:

```bash
python main.py
```

El programa solicitará la longitud y los tipos de caracteres deseados.

## Diagramas y material complementario

El repositorio incluye un diagrama de arquitectura, un diagrama de casos de uso y los PDF **`Diagrama_De_Flujo_Principal.pdf`** y **`Diagrama_Flujo_Motor_Generador.pdf`**, que describen el proceso general y el algoritmo de generación, respectivamente. El flujograma principal actualizado con los nuevos ciclos está disponible en **`Diagrama_Flujo_Principal_Semana8.drawio`** (editable con diagrams.net). Los enlaces a los videos explicativos de entregas anteriores se encuentran en el archivo **`VIDEOS`**.

## Reflexión sobre el impacto de la tecnología

La programación permite transformar una necesidad cotidiana en una herramienta útil, automatizando una tarea que, realizada manualmente, puede dar lugar a patrones fáciles de anticipar. Este proyecto demuestra cómo el pensamiento lógico y las herramientas de software pueden contribuir a mejores prácticas de seguridad digital. Sin embargo, generar una contraseña aleatoria no garantiza por sí solo la protección de una cuenta: también es importante evitar la reutilización de contraseñas, protegerlas y utilizar autenticación multifactor cuando esté disponible.

## Estado del proyecto

Versión funcional de consola para la entrega final de la Semana 8. No incluye interfaz gráfica ni integración con el portapapeles.
