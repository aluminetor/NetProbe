# NetProbe Lab

CLI educativa en Python para aprender diagnóstico de redes: direccionamiento IPv4/IPv6, resolución DNS y conectividad TCP. Complementa un laboratorio AIOps al enfocarse en la obtención de evidencias técnicas.

## Uso
Consulta los comandos disponibles con `python -m netprobe --help` o la ayuda de un comando con `python -m netprobe subnet --help`.
Python 3.10 o superior. No requiere paquetes externos. Desde la raíz:

```bash
python -m netprobe subnet 192.0.2.42/27
python -m netprobe dns localhost
python -m netprobe tcp 127.0.0.1 8080
python -m unittest discover -s tests -v
```

El ejemplo DNS usa `localhost` para que no dependa de un dominio externo.

La IP `192.0.2.42` pertenece a un bloque reservado para ejemplos de documentación.

Para probar TCP, inicia un servidor local en otra terminal con `python -m http.server 8080 --bind 127.0.0.1`. El resultado se imprime como JSON. Un fallo TCP devuelve código 1. Usa únicamente sistemas propios o autorizados.

## Ruta de desarrollo
- [x] Calculadora CIDR
- [x] Resolución DNS
- [x] Diagnóstico TCP individual
- [x] CLI y pruebas
- [ ] Registro histórico JSONL
- [ ] Inspección de certificados TLS
- [ ] Análisis de respuestas HTTP
- [ ] Inventario de servicios autorizados

Consulta [los ejercicios](docs/labs.md). Proyecto personal educativo; no contiene información empresarial.
