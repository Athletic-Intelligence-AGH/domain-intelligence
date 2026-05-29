# Data

Dane projektu — zgodnie z [Cookiecutter Data Science](https://drivenbydata.dev/posts/cookiecutter-data-science/).

| Folder | Opis |
|--------|------|
| `raw/` | Surowe, niemodyfikowalne źródła (CSV, JSON, dumpy API) |
| `interim/` | Pośrednie transformacje, cache, wyniki kroków pipeline |
| `processed/` | Finalne zestawy pod modelowanie i analizy |
| `external/` | Dane z zewnętrznych źródeł (referencje, słowniki) |

Zawartość folderów jest ignorowana przez git (patrz `.gitignore`). Dokumentuj źródła i sposób pozyskania danych w `docs/` lub w README notebooka.
