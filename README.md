# SOC Lab

Laboratorio personal de ciberseguridad enfocado en simular tareas de un analista SOC.

## [DevSecOps · API de alertas SOC](devsecops/)

Pipeline de GitHub Actions con cinco pruebas HTTP, Docker y Trivy. Los hallazgos de severidad alta o crítica bloquean el despliegue temporal.

## Objetivo

Desarrollar herramientas en Python para:

- análisis de logs
- detección de actividad sospechosa
- análisis de tráfico de red
- automatización de tareas de monitoreo

## Tecnologías

- Python
- Scapy
- Pandas
- Linux

## Scripts incluidos

log_analyzer.py → Análisis de logs para detectar IP sospechosas

pcap_analyzer.py → Análisis de tráfico de red en archivos PCAP

brute_force_detector.py → Detección de posibles ataques de fuerza bruta

## Escenario de laboratorio

Los scripts simulan tareas comunes de un Security Operations Center:

- investigación de incidentes
- análisis de tráfico
- detección de amenazas

## Autor

Alexander Santamaria
