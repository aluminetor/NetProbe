# Prácticas de conectividad

1. Subnetting: compara 192.0.2.42/24 y 192.0.2.42/27. Explica máscara y prefijo; el total de direcciones no equivale siempre a hosts utilizables.
2. DNS: resuelve localhost y explica la diferencia entre registros A (IPv4) y AAAA (IPv6).
3. TCP: inicia python -m http.server 8080 --bind 127.0.0.1 en otra terminal. Ejecuta python -m netprobe tcp 127.0.0.1 8080. Detén el servidor y repite.
4. Diagnóstico: distingue un fallo de resolución, rechazo y timeout. El tiempo TCP incluye resolución y establecimiento de conexión; no es latencia ICMP.
5. Extensiones: implementa registro JSONL, comparación histórica, pruebas de errores DNS, y soporte de TLS. No confundir conectividad TCP con salud de una aplicación.

Registra hipótesis, evidencia y conclusión por práctica.

Una conexión TCP exitosa no garantiza que el servicio HTTP responda correctamente.
