from dash import Dash, html, dcc
import plotly.express as px
import pandas as pd

app = Dash(__name__)

df = pd.DataFrame({
    "Day": ["Mon", "Tue", "Wed", "Thu", "Fri"],
    "Value": [10, 15, 13, 20, 18],
})

fig = px.line(
    df,
    x="Day",
    y="Value",
    markers=True,
    title="My Weekly Overview",
)

app.layout = html.Div(
    [
        html.H1("My Personal Dashboard 🚀"),

        html.Div(
            [
                html.H3("This Week"),
                html.H2("76"),
            ]
        ),

        dcc.Graph(figure=fig),
    ],
    style={
        "maxWidth": "1000px",
        "margin": "40px auto",
        "fontFamily": "Arial",
    },
)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8050)