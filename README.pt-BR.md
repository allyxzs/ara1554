# ARA 1554 · City Council Tracker

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1554 logo" width="96">

> Projetos, etapas e votações apertadas — numa só vista da câmara.

## O que faz

Acompanha projetos da câmara municipal informados por você: contagem por etapa, projetos ativos, taxa de aprovação, votações apertadas (margem ≤ 2), projetos parados (>90 dias) e projetos por autor.

- **UI:** council chamber seats — dark premium dashboard, accent `#c084fc`, trilingual EN/PT/ES with selector and saved preference (English by default).
- **Stack:** Python, standard library only, zero dependencies, local/private on `127.0.0.1:15540`.

## Demonstração (offline, dados fictícios, data de referência 2026-12-18)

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

## Captura de tela

![print](assets/print.png)

## Gráfico gerado pela própria ferramenta

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1554 demo                        # offline demo
./bin/ara1554 track exemplo/bills.json   # Entrada de exemplo
./bin/ara1554 grafico assets/grafico.svg  # regenerate chart
./bin/ara1554 serve                       # http://127.0.0.1:15540
./bin/ara1554 --version
make check                               # tests + chart diff + demo + example
```

## API (só local)

- `GET /api/health` → `{"ok":true,"agente":"ara1554","porta":15540}`
- `GET /api/demo` → demo report as JSON
- `POST /api/track` → JSON payload in, JSON report out (see `exemplo/bills.json`)

## Testes

`make test` / `make check` — core logic, deterministic chart, trilingual page (same i18n keys in EN/PT/ES, selector, localStorage) and the three READMEs. CI on ubuntu-24.04 runs tests + demo + example + chart diff.

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1`, só biblioteca padrão, zero dependências, sem rede externa, sem CDN, sem telemetria. Seus dados nunca saem da sua máquina.

## Limites honestos

Apenas auxílio educacional de planejamento — **não é aconselhamento jurídico** nem fonte oficial. Regras eleitorais, de financiamento de campanha, orçamento, acesso à informação e processo legislativo variam por jurisdição e mudam; tetos, prazos e formulários devem ser confirmados no órgão eleitoral/tribunal/autoridade pública oficial ou com advogado qualificado. Ele raciocina só sobre os dados que você digita; não busca nada e não prova nada sobre o mundo real.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
