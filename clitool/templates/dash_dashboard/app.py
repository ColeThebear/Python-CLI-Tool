# Defines the main application for a Dash dashboard

import dash
from dash import html
from components.layout import layout

app = dash.Dash(__name__)
app.layout = layout

if __name__ == "__main__":
    app.run(debug=True)