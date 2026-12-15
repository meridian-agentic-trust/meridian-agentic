// Node 18+. Unpaid call returns 402 with x402 payment requirements.
const res = await fetch("https://meridian-verify.musicapositiva1.workers.dev/verify", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ tipo: "transaccion", contenido: "0x<64-hex-hash>" }),
});
console.log(res.status, await res.text());
