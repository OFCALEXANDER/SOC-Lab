# SOC API · DevSecOps con GitHub Actions

[Ver ejecuciones](https://github.com/OFCALEXANDER/SOC-Lab/actions/workflows/soc-devsecops.yml) · [Configuración](../.github/workflows/soc-devsecops.yml) · [Pruebas](test_api.py)

¿Cómo evitar que una imagen con vulnerabilidades graves llegue al entorno de pruebas? Este laboratorio usa una API de alertas ficticias para demostrar el control de entrega. No requiere credenciales ni acceso a infraestructura externa del usuario.

## Qué comprueba el pipeline

| Etapa | Evidencia en Actions | Condición para continuar |
| --- | --- | --- |
| Contrato HTTP | Cinco pruebas de Python | Respuestas, cabeceras y acceso de solo lectura correctos |
| Construcción | Imagen local soc-api:ci | Docker completa la construcción con usuario sin privilegios |
| Trivy | Tabla de vulnerabilidades de la imagen | El escaneo termina correctamente sin hallazgos HIGH ni CRITICAL |
| Despliegue temporal | Respuesta de /health | El contenedor responde en el runner y luego se elimina |

El flujo se activa con cambios en esta carpeta o en el propio workflow, en pushes y pull requests. También se puede iniciar desde **Actions → SOC API DevSecOps → Run workflow**.

Trivy recibe un archivo de la imagen sin acceso al socket de Docker. Si encuentra vulnerabilidades altas o críticas, devuelve código 1. Un fallo al descargar la base de datos también detiene la entrega. Revisa el log para distinguir ambas causas. El control impide el despliegue temporal dentro del flujo. Para exigirlo antes de fusionar una rama se necesita configurar una regla del repositorio.

## Reproducir desde la raíz del repositorio

Con Python 3, Docker y acceso a Internet para obtener las imágenes y la base de datos de Trivy, ejecuta en Bash:

```bash
set -e
python3 -m unittest discover -s devsecops -v
docker build -t soc-api:ci devsecops
docker save soc-api:ci -o image.tar
docker run --rm -v "$PWD/image.tar:/image.tar:ro" aquasec/trivy:0.70.0 image \
  --input /image.tar --scanners vuln --severity HIGH,CRITICAL --exit-code 1
docker run --rm --read-only --cap-drop ALL --security-opt no-new-privileges \
  -p 127.0.0.1:8080:8080 soc-api:ci
```

Desde otra terminal:

```bash
curl -i http://127.0.0.1:8080/alerts/summary
```

Respuesta esperada con datos sintéticos:

```json
{"counts": {"low": 7, "medium": 3, "high": 1, "critical": 0}, "total": 11}
```

Las alertas de ejemplo son datos de la aplicación. Trivy evalúa los paquetes de la imagen independientemente de esos valores.

## Experimento de bloqueo

En una rama de práctica, cambia el total esperado de 11 a 12 en test_api.py. Sube el cambio y comprueba que falla el contrato y se omiten las etapas posteriores. Restaura el valor y compara las dos ejecuciones. Si Trivy detecta un problema, identifica el paquete y la versión corregida, actualiza la imagen base y repite el análisis.

**Alcance:** laboratorio personal con servidor HTTP de demostración. No publica imágenes, no despliega en producción y no sustituye una evaluación de seguridad de una API real.
