# Pruebas de layout y linter (`tests/`)

Ejecuta toda la suite con:

```bash
python -m unittest discover -s tests
```

Cada archivo `tests/cases/case_*.py` renderiza un escenario SAP Horizon con `scripts/sap_layouts.py` y valida geometría, contraste WCAG 2.1 AA, animaciones, iconos SAP BTP / SAP Fiori Horizon y reglas de `scripts/ux_lint.py`.
