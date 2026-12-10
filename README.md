# ms-chao-pguanoluisa

Microservicio HTTP en Python (librería estándar) que responde el saludo de despedida y un endpoint de salud para OpenShift.

## Endpoints

- `GET /chao`: responde `200` en texto plano con `chao`.
- `GET /live`: responde `200` en texto plano con `ok` (usado por `livenessProbe` en OpenShift).
- Cualquier otra ruta: responde `404` con `no encontrado`.

## Variables de entorno

- `PORT`: puerto HTTP de escucha (por defecto `8000`). En OpenShift se inyecta desde `k8s/configmap.yaml` (`ms-chao-config`).

## Prueba local

Con Python:

```bash
PORT=8001 python3 main.py
curl http://localhost:8001/chao   # chao
curl http://localhost:8001/live   # ok
```

Con Docker:

```bash
docker build -t ms-chao:local .
docker run --rm -p 8001:8000 -e PORT=8000 ms-chao:local
curl http://localhost:8001/chao
```

## CI/CD y despliegue en OpenShift

Cada `push` a `main` ejecuta `.github/workflows/ci-cd.yml`:
1. Construye la imagen y la publica en `docker.io/pabloguanoluisa1/ms-chao-pguanoluisa` con los tags `<sha>` y `latest`.
2. Inicia sesión en OpenShift, aplica `k8s/` (`ConfigMap`, `Deployment`, `Service`, `HorizontalPodAutoscaler`), actualiza la imagen del Deployment al `<sha>` del commit y valida `oc rollout status`.

### Secrets y Variables en GitHub Actions

- **Secrets**: `DOCKERHUB_PAT`, `OPENSHIFT_SERVER`, `OPENSHIFT_TOKEN`, `OPENSHIFT_NAMESPACE`.
- **Variable**: `DOCKERHUB_USERNAME` (`pabloguanoluisa1`).

### Decisiones técnicas

- `k8s/deployment.yaml` apunta a `:latest` y omite `replicas` para no entrar en conflicto con el `HPA` (`CPU 80%`, `minReplicas: 1`, `maxReplicas: 3`); el pipeline fija el tag exacto `:<sha>` con `oc set image`.
- El `Dockerfile` usa `USER 1001` para ser compatible con los UID aleatorios de OpenShift.
- `workflow_dispatch` permite relanzar el despliegue manualmente tras el apagado automático de 12 h del Developer Sandbox.
