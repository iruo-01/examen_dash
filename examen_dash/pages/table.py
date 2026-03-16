import dash
from dash import html, dcc, dash_table, callback, Input, Output
import dash_bootstrap_components as dbc
import pandas as pd

# 1. Enregistrement unique de la page
dash.register_page(__name__, path='/', title='Tableau')

# 2. Préparation des données 
df = pd.read_csv("datas/avocado.csv")
# On supprime les colonnes inutiles mentionnées dans le sujet
cols_to_exclude = ["Unnamed: 0", "4046", "4225", "4770"]
df_display = df.drop(columns=cols_to_exclude, errors='ignore')

# 3. Création de la carte de filtres
filter_card = dbc.Card(
    dbc.CardBody([
        html.H4("Filtres de recherche", className="card-title"),
        
        html.Label("Région :", className="mt-2 fw-bold"),
        dcc.Dropdown(
            id="region-filter",
            options=[{'label': r, 'value': r} for r in sorted(df_display['region'].unique())],
            value='Albany',  # Valeur par défaut
            clearable=False,
            className="mb-3"
        ),
        
        html.Label("Type d'avocat :", className="fw-bold"),
        dcc.Dropdown(
            id="type-filter",
            options=[{'label': t, 'value': t} for t in df_display['type'].unique()],
            value='conventional',
            clearable=False,
        ),
    ]),
    className="shadow-sm bg-light"
)

# 4. Le Layout (La disposition sur la page)
layout = dbc.Container([
    html.H1("Affichage des données", className="text-center my-4"),
    
    dbc.Row([
        # Filtres à gauche
        dbc.Col(filter_card, md=4),
        
        # Tableau à droite
        dbc.Col([
            dash_table.DataTable(
                id="data-table",
                columns=[{"name": i, "id": i} for i in df_display.columns],
                data=df_display.to_dict('records'),
                page_size=10,
                style_table={'overflowX': 'auto'}
            )
        ], md=8)
    ])
], fluid=True)

# 5. Callback (Le "cerveau" qui relie les menus au tableau)
@callback(
    Output("data-table", "data"),
    [Input("region-filter", "value"), Input("type-filter", "value")]
)
def update_table(region, avocado_type):
    dff = df_display.copy()
    if region:
        dff = dff[dff["region"] == region]
    if avocado_type:
        dff = dff[dff["type"] == avocado_type]
    return dff.to_dict('records')