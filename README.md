# Servicio HTTP chao

El servicio responde `chao` con estado HTTP 200 a las solicitudes GET.

## Ejecutar con Python

```powershell
python main.py
```

Prueba el servicio en otra terminal:

```powershell
curl http://localhost:8000
```

## Crear y ejecutar la imagen Docker

Desde esta carpeta:

```powershell
docker build -t ms-chao-pguanoluisa .
docker run --rm -p 8000:8000 ms-chao-pguanoluisa
```
