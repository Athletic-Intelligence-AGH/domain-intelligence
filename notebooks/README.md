# Notebooks

Folder na analizy interaktywne w Jupyter / JupyterLab.

## Struktura

| Folder | Przeznaczenie |
|--------|---------------|
| `exploratory/` | EDA, szybkie analizy, proof-of-concept |
| `experiments/` | testy modeli, feature engineering, A/B analizy |
| `reports/` | notebooki do prezentacji wyników (stabilne, czytelne) |

## Konwencje

- Nazewnictwo: `YYYY-MM-DD_krotki-opis.ipynb` (np. `2026-05-29_domain-eda.ipynb`)
- Notebooki w `reports/` powinny być self-contained lub importować kod z `src/`
- Logika wielokrotnego użytku → przenieś do `src/`, notebook zostaje jako orchestracja i wizualizacja
- Duże dane trzymaj w `data/`, nie w notebooku

## Uruchomienie

```bash
# z katalogu głównego projektu
jupyter lab notebooks/
```
