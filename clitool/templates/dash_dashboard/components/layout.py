# Defines the layout for a Dash dashboard application

from dash import html, dcc

layout = html.Div([
    html.H1("Dash Dashboard"),
    dcc.Input(id="input", type="text"),
    html.Div(id="output")
])
