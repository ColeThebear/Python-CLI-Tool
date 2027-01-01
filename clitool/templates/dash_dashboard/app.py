# Defines the main application for a Dash dashboard

import os

import dash

from components.layout import layout

app = dash.Dash(__name__)
app.layout = layout

if __name__ == "__main__":
    # Debug mode exposes an interactive console, so it must be switched on explicitly
    app.run(debug=os.environ.get("DASH_DEBUG") == "1")
