# ARA 1030 — Monitor de Biodiversidade

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="72" alt="ARA 1030 logo">

> Um vigia do dossel sobre suas contagens: Shannon, riqueza e alertas por habitat.

## O que faz

- Calcula **riqueza, índice de Shannon H′, equitabilidade de Pielou e participação da dominante** por habitat a partir de contagens de espécies.
- Alertas de riqueza baixa, dominância de uma espécie e queda de riqueza frente a uma linha de base definida por você.
- Interface noturna de dossel com cartões de habitat, barras de espécies e nota geral de saúde.
- Interface trilíngue (inglês padrão, português, espanhol) com preferência salva.

## Demo determinística

![Interface](assets/print.png)

Saída da demo (real, de `./bin/ara{n} demo`):

```text
Biodiversity Monitor demo (fictional counts, fixed reference): overall canopy health 46/100
{
  "input": {
    "habitats": [
      {
        "name": "Gallery forest",
        "baselineRichness": 9,
        "counts": {
          "toucan": 14,
          "howler monkey": 9,
          "agouti": 22,
          "morpho butterfly": 31,
          "leafcutter ant": 48,
          "tree frog": 26,
          "capybara": 7,
          "harpy eagle": 2
        }
      },
      {
        "name": "Wetland edge",
        "baselineRichness": 8,
        "counts": {
          "heron": 18,
          "ibis": 25,
          "caiman": 6,
          "dragonfly": 64,
          "frog": 40,
          "snail kite": 4
        }
      },
      {
        "name": "Degraded pasture",
        "baselineRichness": 10,
        "counts": {
          "cattle egret": 72,
          "grasshopper": 55,
          "fire ant": 90
        }
      }
    ]
  },
  "habitats": [
    {
      "name": "Gallery forest",
      "richness": 8,
… (135 more lines — full JSON: ./bin/ara1030 demo)
```

## Gráfico gerado pelo código

![grafico](assets/grafico.svg)

## Como rodar

Abra a interface (inglês por padrão; seletor EN/PT/ES, preferência salva):

```sh
make serve        # http://127.0.0.1:10300
```

Linha de comando:

```sh
./bin/ara1030 demo
./bin/ara1030 monitorar exemplo/contagens-exemplo.json
./bin/ara1030 grafico assets/grafico.svg
./bin/ara1030 --version
```

Escrito em Python (só biblioteca padrão). Entrada de exemplo (`exemplo/contagens-exemplo.json`):

```json
{
  "habitats": [
    {
      "name": "Gallery forest",
      "baselineRichness": 9,
      "counts": {
        "toucan": 14,
        "howler monkey": 9,
        "agouti": 22,
        "morpho butterfly": 31,
        "leafcutter ant": 48,
        "tree frog": 26,
        "capybara": 7,
        "harpy eagle": 2
      }
    },
    {
      "name": "Wetland edge",
      "baselineRichness": 8,
      "counts": {
        "heron": 18,
        "ibis": 25,
        "caiman": 6,
        "dragonfly": 64,
        "frog": 40,
        "snail kite": 4
      }
    },
    {
      "name": "Degraded pasture",
      "baselineRichness": 10,
      "counts": {
        "cattle egret": 72,
        "grasshopper": 55,
        "fire ant": 90
      }
    }
  ]
}
```

## API JSON local

| Endpoint | Descrição |
|---|---|
| `GET /api/health` | Vida + agente/porta |
| `GET /api/demo` | Indicadores da demo (contagens fictícias) |
| `POST /api/monitorar` | Indicadores + alertas para as contagens JSON acima |

## Testes

```sh
make check
```

`make check` roda a suíte completa (incluindo as checagens trilíngues: dicionários EN/PT/ES com chaves idênticas, seletor + preferência salva e os três READMEs), regenera o gráfico e confere byte a byte, e roda a demo e o comando principal no exemplo. Funciona offline, só biblioteca padrão.

## Privacidade

Roda só em `127.0.0.1:10300`. Sem rede externa, sem CDN, sem telemetria, sem conta. Seus dados nunca saem desta máquina; a demo usa dados fictícios fixos e data de referência fixa.

## Limites honestos

Os indicadores resumem as contagens que você fornece — não detectam espécies não levantadas, não corrigem erros de identificação e não substituem avaliação de biodiversidade por ecólogos qualificados nem protocolos oficiais de monitoramento. Esforço de amostragem e sazonalidade mudam os números; compare o comparável.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
