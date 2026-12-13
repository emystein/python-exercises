# Python exercises

Ejercicios de algoritmos en Python con pruebas automatizadas.

## Instalación

Desde la raíz del repositorio, instalá Pipenv y las dependencias del proyecto:

```bash
./setup.sh
```

El script instala Pipenv y las dependencias necesarias para las pruebas.

## Ejecutar las pruebas

```bash
python -m pipenv run pytest
```

Para ejecutar un archivo de pruebas específico:

```bash
python -m pipenv run pytest tests/test_two_sum.py
```

