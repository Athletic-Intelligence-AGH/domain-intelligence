# domain-intelligence

Projekt analizy danych i data science.

## Struktura folderów

```
domain-intelligence/
├── notebooks/          # Jupyter — EDA, eksperymenty, raporty
│   ├── exploratory/
│   ├── experiments/
│   └── reports/
├── data/               # Dane (raw → interim → processed)
│   ├── raw/
│   ├── interim/
│   ├── processed/
│   └── external/
├── src/                # Moduły Python (logika wielokrotnego użytku)
├── scripts/            # Skrypty CLI / one-off (pobieranie, ETL)
├── models/             # Wytrenowane modele, artefakty ML
├── outputs/            # Wygenerowane wykresy, tabele, eksporty
│   ├── figures/
│   └── tables/
├── config/             # Konfiguracja (YAML, parametry)
├── tests/              # Testy jednostkowe
└── docs/               # Dokumentacja projektu
```

Szczegóły: [notebooks/README.md](notebooks/README.md), [data/README.md](data/README.md).