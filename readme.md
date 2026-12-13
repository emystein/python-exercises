# Python exercises

Ejercicios de algoritmos en Python con pruebas automatizadas.

## Instalación

Desde la raíz del repositorio, instalá Pipenv y las dependencias del proyecto:

```bash
./setup.sh
```

El script instala pip si falta usando `pacman`, crea un entorno virtual en `.venv`
e instala allí Pipenv y las dependencias para las pruebas.
La instalación de `python-pip` no pide confirmación de pacman; `sudo` puede pedir tu contraseña.

## Ejecutar las pruebas

```bash
./run-tests.sh
```

Para ejecutar un archivo de pruebas específico:

```bash
./run-tests.sh tests/test_two_sum.py
```

