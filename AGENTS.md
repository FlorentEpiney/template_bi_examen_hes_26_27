# Examen Streamlit

## General indications
- Most *important at the top*
- *No scrolling* on the page
- *Interactivity*
- *Color* balance
- It must be able to *answer business questions*
- Track *evolution over time*
- Enrich with *objectives* (make them up) with *KPIs*
- *Break down* by geography, products, customers, etc.
- Add *tiles*
- Tile: most important indicators (i.e., measures), sum, mean, variation vs. previous year, previous week, etc. (not too many min & max)
- Tile at the top (everything that stands out at a glance)
- *Line chart* with 2 lines (comparison with previous year). The current year line must be bolder.
- No *pie chart* with more than 5 slices
- Keep a *table with raw data* (at the bottom, on another page, or as a *tooltip*)
- On all charts, tooltips

## Project Architecture
```
examen/
├── data/
│   └── ....csv
├── src/
│   ├── .streamlit/
│   │   └── config.toml
│   ├── app.py 
│   ├── data.py
│   ├── filters.py
│   ├── config.py 
│   ├── charts.py
│   ├── kpis.py
│   └── 
├── QUESTION.md
├── README.md
└── AGENTS.md
```

### Code layout

| File | Responsibility |
|---|---|
| `app.py` | the page, top to bottom (Streamlit re-runs it on every interaction) |
| `config.py` | define constants |
| `data.py` | load Excel, clean, add derived columns, cache |
| `filters.py` | `Filters` state + `apply_filters()` |
| `kpis.py` | KPI definitions (add one = add a line to `KPIS`) |
| `charts.py` | one function per Plotly figure + shared template |
| `.streamlit/config.toml` | theme colours and server options |

## Steps

1. Import the data from xlsx
1. Define the buisness question (write it down into a QUESTIONs.md)
1. Define objectives
1. First Page
    1. Title
    1. Logo
    1. Filters
    1. Tiles (with comparison with previous period) and objectives / KPI
    1. Line charts: measures of products over the time
1. Seconde Page
    1. Map
    1. Bar charts pro region according to the map
    1. Camember
1. Third Page
    1. Table with row data
