import dash
from dash import Dash, html
import dash_bootstrap_components as dbc

app = Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    use_pages=True
)

app.layout = dbc.Container([

    dbc.NavbarSimple(
        brand="Examen Dash",
        color="primary",
        dark=True,
        className="mb-4",
        children=[
            dbc.NavItem(dbc.NavLink("Tableau", href="/")),
            dbc.NavItem(dbc.NavLink("Comparaison", href="/compare")),
        ],
    ),

    dash.page_container

], fluid=True)

if __name__ == "__main__":
    app.run(debug=True)
