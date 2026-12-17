# ARA 1030 — Monitor de Biodiversidad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="72" alt="ARA 1030 logo">

> Un vigía del dosel sobre tus conteos: Shannon, riqueza y alertas por hábitat.

## Qué hace

- Calcula **riqueza, índice de Shannon H′, equidad de Pielou y participación de la dominante** por hábitat desde conteos de especies.
- Alertas de riqueza baja, dominancia de una especie y caída de riqueza frente a una línea base que defines tú.
- Interfaz nocturna de dosel con tarjetas de hábitat, barras de especies y nota general de salud.
- Interfaz trilingüe (inglés por defecto, portugués, español) con preferencia guardada.

## Demo determinista

![Interfaz](assets/print.png)

Salida de la demo (real, de `./bin/ara{n} demo`):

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

## Gráfico generado por el código

![grafico](assets/grafico.svg)

## Cómo ejecutar

Abre la interfaz (inglés por defecto; selector EN/PT/ES, preferencia guardada):

```sh
make serve        # http://127.0.0.1:10300
```

Línea de comando:

```sh
./bin/ara1030 demo
./bin/ara1030 monitorar exemplo/contagens-exemplo.json
./bin/ara1030 grafico assets/grafico.svg
./bin/ara1030 --version
```

Escrito en Python (solo biblioteca estándar). Entrada de ejemplo (`exemplo/contagens-exemplo.json`):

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

| Endpoint | Descripción |
|---|---|
| `GET /api/health` | Vida + agente/puerto |
| `GET /api/demo` | Indicadores de la demo (conteos ficticios) |
| `POST /api/monitorar` | Indicadores + alertas para los conteos JSON anteriores |

## Pruebas

```sh
make check
```

`make check` ejecuta la suite completa (incluidas las comprobaciones trilingües: diccionarios EN/PT/ES con claves idénticas, selector + preferencia guardada y los tres README), regenera el gráfico y lo compara byte a byte, y ejecuta la demo y el comando principal con el ejemplo. Funciona sin conexión, solo biblioteca estándar.

## Privacidad

Se ejecuta solo en `127.0.0.1:10300`. Sin red externa, sin CDN, sin telemetría, sin cuenta. Tus datos nunca salen de esta máquina; la demo usa datos ficticios fijos y una fecha de referencia fija.

## Límites honestos

Los indicadores resumen los conteos que proporcionas: no detectan especies no relevadas, no corrigen errores de identificación y no sustituyen una evaluación de biodiversidad por ecólogos calificados ni protocolos oficiales de monitoreo. El esfuerzo de muestreo y la estacionalidad cambian los números; compara lo comparable.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
