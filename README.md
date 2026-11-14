# Sales Analytics & Forecasting
Analyse de données commerciales avec Pandas, calcul de KPI, agrégations par mois/catégorie/région et prévision illustrative des ventes mensuelles.

## Lancement
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m src.pipeline
```
Les fichiers générés sont placés dans `data/` et `outputs/`. Les CSV peuvent être importés dans Power BI.
La prévision utilise une régression linéaire simple et doit être considérée comme une démonstration. Pour un cas réel, ajouter une validation temporelle, une baseline et des modèles saisonniers.
