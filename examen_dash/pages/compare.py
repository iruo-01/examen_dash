import os
import dash
from dash import html, dcc, callback, Input, Output
import dash_bootstrap_components as dbc
import plotly.express as px
import pandas as pd

# Enregistrement de la page
dash.register_page(__name__, path='/compare', title='Comparaison des régions')

# Chargement des données
df = pd.read_csv("datas/avocado.csv")

# Layout de la page
layout = dbc.Container([
    html.H1("Comparaison des prix par région", className="text-center my-4"),
    
    # Ligne 1 : Menus déroulants de sélection
    dbc.Row([
        dbc.Col([
            html.Label("Région 1 :", className="fw-bold"),
            dcc.Dropdown(
                id="region-1",
                options=[{'label': r, 'value': r} for r in sorted(df['region'].unique())],
                value='Albany',
                clearable=False
            )
        ], md=6),
        dbc.Col([
            html.Label("Région 2 :", className="fw-bold"),
            dcc.Dropdown(
                id="region-2",
                options=[{'label': r, 'value': r} for r in sorted(df['region'].unique())],
                value='Boston',
                clearable=False
            )
        ], md=6),
    ], className="mb-4"),
    
    # Ligne 2 : Graphiques côte à côte
    dbc.Row([
        dbc.Col(dcc.Graph(id="graph-region-1"), md=6),
        dbc.Col(dcc.Graph(id="graph-region-2"), md=6),
    ])
], fluid=True)

# Callback pour mettre à jour les graphiques dynamiquement
@callback(
    [Output("graph-region-1", "figure"), Output("graph-region-2", "figure")],
    [Input("region-1", "value"), Input("region-2", "value")]
)
def update_comparison_graphs(reg1, reg2):
    # Création des deux graphiques
    fig1 = px.line(df[df['region'] == reg1], x="Date", y="AveragePrice", title=f"Évolution à {reg1}")
    fig2 = px.line(df[df['region'] == reg2], x="Date", y="AveragePrice", title=f"Évolution à {reg2}")
    
    # Mise en page minimale pour plus de lisibilité
    fig1.update_layout(margin=dict(l=20, r=20, t=50, b=20))
    fig2.update_layout(margin=dict(l=20, r=20, t=50, b=20))
    
    return fig1, fig2