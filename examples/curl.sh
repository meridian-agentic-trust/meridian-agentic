# Unpaid call: returns 402 with x402 payment requirements (expected)
curl -i -X POST https://meridian-verify.trust-agentic.workers.dev/verify \
  -H 'Content-Type: application/json' \
  -d '{"tipo":"noticia","contenido":"<claim>","fuente_alegada":"https://<source-url>"}'
