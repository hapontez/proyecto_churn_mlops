# Proyecto Churn MLOps

Este proyecto corresponde a una práctica inicial del módulo de MLOps.

El objetivo es construir una estructura básica de trabajo para un proyecto de Machine Learning que permita:

- Preparar datos.
- Entrenar un modelo.
- Evaluar métricas.
- Guardar el modelo entrenado.
- Exponer el modelo mediante una API.
- Ejecutar pruebas básicas.

## Problema del proyecto

Se trabajará con un caso simplificado de predicción de abandono de clientes, conocido como churn.

El modelo intentará predecir si un cliente podría abandonar un servicio, utilizando variables como edad, antigüedad, saldo promedio, reclamos y uso de aplicación móvil.

## Estructura del proyecto

```text
proyecto_churn_mlops
├── data
├── notebooks
├── src
├── models
├── api
├── tests
├── docs
├── README.md
└── requirements.txt
```

## Carpetas principales

- `data`: contiene los datos del proyecto.
- `notebooks`: contiene análisis exploratorios.
- `src`: contiene los scripts principales del modelo.
- `models`: contiene el modelo entrenado.
- `api`: contiene la API del modelo.
- `tests`: contiene pruebas automáticas.
- `docs`: contiene documentación y métricas.

## Flujo inicial del proyecto

El flujo básico será:

1. Preparar los datos.
2. Entrenar el modelo.
3. Evaluar el modelo.
4. Guardar las métricas.
5. Crear una API básica.
6. Probar el funcionamiento inicial.

## Control de versiones

Este proyecto utiliza Git para registrar cambios y GitHub para respaldar el repositorio en la nube.

El uso de commits permite mantener trazabilidad sobre los cambios realizados en el código, la documentación y la estructura del proyecto.

## Variables (Diccionario de Datos)
Variable    Tipo de Dato    Descripción 
Edad    Numérico(int)   Edad cronológica del cliente en años. Permite identificar segmentos de edad con mayor tendencia al abandono.
Antiguedad  Numérico(int)  Tiempo (en meses) que el cliente lleva con el servicio. Los clientes nuevos suelen tener una tasa de abandono distinta a los fidelizados.
Saldo   Numérico(float) Promedio de saldo en la cuenta del cliente. Un saldo decreciente puede ser un indicador temprano de desinterés en el servicio.
Reclamos    Numérico(int)   Cantidad de quejas registradas por el cliente en el último periodo. Es una de las variables con mayor correlación directa con el abandono
Uso App Binario(0/1)    Indica si el cliente ha iniciado sesión en la aplicación móvil recientemente. El uso de canales digitales suele estar vinculado a una mayor retención. 