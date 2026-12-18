# ARA 1554 · City Council Tracker

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1554 logo" width="96">

> Proyectos, etapas y votaciones reñidas — en una sola vista del concejo.

## Qué hace

Sigue los proyectos del concejo municipal que usted aporta: conteo por etapa, proyectos activos, tasa de aprobación, votaciones reñidas (margen ≤ 2), proyectos estancados (>90 días) y por autor.

- **UI:** council chamber seats — dark premium dashboard, accent `#c084fc`, trilingual EN/PT/ES with selector and saved preference (English by default).
- **Stack:** Python, standard library only, zero dependencies, local/private on `127.0.0.1:15540`.

## Demostración (sin conexión, datos ficticios, fecha de referencia 2026-12-18)

```bash
./bin/ara1554 demo
```

```json
{
  "agent": "ara1554",
  "reference_date": "2026-12-18",
  "seats": 21,
  "total_bills": 6,
  "by_stage": {
    "proposed": 1,
    "committee": 1,
    "debate": 1,
    "voted": 1,
    "enacted": 1,
    "archived": 1
  },
  "active_bills": 4,
  "decided": 3,
  "approved": 2,
  "approval_rate_pct": 67,
  "close_votes": [
    {
      "id": "PL 087/2026",
      "votes_for": 11,
      "votes_against": 10,
      "margin": 1
    }
  ],
  "stale_bills": [
    {
      "id": "PL 112/2026",
      "stage": "committee",
      "days_without_update": 170
    }
  ],
  "bills_by_author": {
    "Ana": 2,
    "Bruno": 1,
    "Carla": 2,
    "Diego": 1
  },
  "disclaimer": "Educational tracker over supplied data; not legal advice. Confirm in official council records."
}
```

## Captura de pantalla

![print](assets/print.png)

## Gráfico generado por la propia herramienta

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1554 demo                        # offline demo
./bin/ara1554 track exemplo/bills.json   # Entrada de ejemplo
./bin/ara1554 grafico assets/grafico.svg  # regenerate chart
./bin/ara1554 serve                       # http://127.0.0.1:15540
./bin/ara1554 --version
make check                               # tests + chart diff + demo + example
```

## API (solo local)

- `GET /api/health` → `{"ok":true,"agente":"ara1554","porta":15540}`
- `GET /api/demo` → demo report as JSON
- `POST /api/track` → JSON payload in, JSON report out (see `exemplo/bills.json`)

## Pruebas

`make test` / `make check` — core logic, deterministic chart, trilingual page (same i18n keys in EN/PT/ES, selector, localStorage) and the three READMEs. CI on ubuntu-24.04 runs tests + demo + example + chart diff.

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1`, solo biblioteca estándar, cero dependencias, sin red externa, sin CDN, sin telemetría. Sus datos nunca salen de su máquina.

## Límites honestos

Solo ayuda educativa de planificación — **no es asesoramiento legal** ni fuente oficial. Las normas electorales, de financiación de campañas, presupuesto, acceso a la información y proceso legislativo varían por jurisdicción y cambian; topes, plazos y formularios deben verificarse en la autoridad electoral/judicial/pública oficial o con un abogado cualificado. Razona solo sobre los datos que usted escribe; no busca nada ni prueba nada sobre el mundo real.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
