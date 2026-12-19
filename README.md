# Housing Affordability and Regional Inequality in England and Wales

**Abbas Haider · Independent research portfolio · December 2026**

This project investigates differences in housing affordability across local authorities, changes over time, the sensitivity of earnings–house-price associations to econometric specification, and one-year-ahead prediction of affordability ratios. It is an independent portfolio project, not research affiliated with Harvard University or ONS.

## Research report

[Read the research report (PDF)](report/Abbas_Haider_Housing_Economics_Research_Report.pdf).

## Data

The Office for National Statistics (ONS), [House price to workplace-based earnings ratio, 2025 edition](https://www.ons.gov.uk/peoplepopulationandcommunity/housing/datasets/ratioofhousepricetoworkplacebasedearningslowerquartileandmedian/current), released 26 March 2026, tables 5a–5c. The workbook contains median house sale prices, median workplace-based annual earnings and their ratio. The complete panel comprises 9,222 authority-year rows (318 authorities, 1997–2025); the primary analysis uses 2003–2025, with 7,292 complete regression observations.

The supplied original workbook is unchanged. SHA-256:
`585bc98112e801fc3dd45dbc5238d05c6507d4e48dc3ec3afab4867eded1c2f4`

Source: Office for National Statistics. Crown copyright 2026. Data reuse under [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), as stated in the workbook. The data licence is not a source-code licence.

## Reproduce the project

Run from the repository root, with Python 3 (the original project was developed in Python 3.13). A fresh virtual environment is recommended:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python research.py
python analysis.py
python database.py
python visualisation.py
python econometrics.py
python forecasting.py
```

On macOS/Linux use `source .venv/bin/activate` instead of the PowerShell activation command. Close plot windows if a plotting script is waiting for interaction. For noninteractive rendering set `MPLBACKEND=Agg` in the environment (PowerShell: `$env:MPLBACKEND = "Agg"`).

The dependencies are the original unpinned list; exact versions of the original environment were not recorded. Running the scripts overwrites corresponding files under `outputs/`. The included outputs are the original submitted results; independently rerun audit outputs are separate.

## Project structure

| File or folder | Purpose |
|---|---|
| `data/housing_affordability.xlsx` | Source ONS workbook |
| `research.py` | Workbook extraction, reshaping, merging and cleaning |
| `analysis.py` | Data quality and descriptive statistics |
| `database.py` | SQLite storage and SQL queries |
| `visualisation.py` | Historical and geographical figures |
| `econometrics.py` | Pooled OLS, fixed effects and robustness checks |
| `forecasting.py` | Chronological one-year forecasting and baseline comparisons |
| `outputs/` | Original cleaned data, SQLite database, figures and model results |
| `audit/` | Independent regression check and rerun evidence |
| `report/` | Research report |

## Key findings

- In 2025, the median of local-authority affordability ratios was 12.22 in London and 4.835 in the North East. These are unweighted medians across authorities, not official aggregate regional ratios.
- Across observed local authorities, the median ratio increased from 6.13 in 2003 to 9.41 in 2021 and declined to 8.03 in 2025.
- Earnings coefficients differ substantially across specifications: pooled OLS 1.676; two-way fixed effects −0.133; excluding 2025 −0.135; first differences 0.012 (p = 0.174). These are conditional associations, not estimates of causal effects.

### Retrospective held-out forecasting (target years 2023–2025)

| Model | MAE ↓ | RMSE ↓ | R² |
|---|---:|---:|---:|
| Persistence | 0.5992 | 0.8498 | 0.9240 |
| Linear regression | 0.8663 | 1.1009 | 0.8724 |
| Random forest | 0.9159 | 1.1905 | 0.8508 |

The persistence benchmark had the lowest errors in the held-out period. A more complex model did not necessarily improve predictive accuracy.

![Regional affordability in 2025](outputs/regional_affordability.png)

## Verification and limitations

The cleaned CSV and SQLite records were reproduced from the original workbook and matched. An independent NumPy/SciPy calculation reproduced all submitted econometric coefficients, standard errors and confidence intervals. The original statsmodels script could not be rerun in the independent review environment because statsmodels was unavailable. Forecasting was rerun: persistence and linear regression matched; the random forest MAE changed slightly (0.9155 versus 0.9159), with no change in model ranking. The exact cause of the difference was not established. See [audit notes](audit/README.md).

The affordability ratio uses individual workplace-based earnings and does not account for household income, mortgage terms, wealth or other financing constraints. Missingness, changing housing composition and data definitions constrain comparisons. The 2025 earnings data are provisional. A single revised data vintage and fixed retrospective split do not establish real-time forecasting performance. No causal housing-policy claim is made.

## References

- [ONS: Housing affordability in England and Wales, 2025](https://www.ons.gov.uk/peoplepopulationandcommunity/housing/bulletins/housingaffordabilityinenglandandwales/2025)
- [ONS: Housing affordability in England and Wales quality and methodology information](https://www.ons.gov.uk/peoplepopulationandcommunity/housing/methodologies/housingaffordabilityinenglandandwalesqmi)

The author executed the project locally with AI-assisted coding, review and editing support. This work is not peer-reviewed.
