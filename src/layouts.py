from dash import dcc, html
import dash_bootstrap_components as dbc

def get_layout(data, regions, avocado_types):
	return dbc.Container([
		# Header
		dbc.Row([
			dbc.Col([
				html.Div([
					html.P("🥑", className="text-center", style={"fontSize": "48px", "margin": "0"}),
					html.H1("Avocado Analytics", className="text-center text-white fw-bold mt-3"),
					html.P(
						"Analyze the behavior of avocado prices and the number of avocados sold in the US between 2015 and 2018",
						className="text-center text-muted",
						style={"maxWidth": "600px", "margin": "0 auto"}
					),
				], className="py-5", style={"backgroundColor": "#222222"})
			], width=12)
		], className="mb-4"),
		
		# Filters Card
		dbc.Row([
			dbc.Col([
				dbc.Card([
					dbc.CardBody([
						dbc.Row([
							dbc.Col([
								html.Label("Region", className="fw-bold text-primary mb-2"),
								dcc.Dropdown(
									id="region-filter",
									options=[{"label": region, "value": region} for region in regions],
									value="Albany",
									clearable=False,
									className="mb-3",
								),
							], md=4),
							dbc.Col([
								html.Label("Type", className="fw-bold text-primary mb-2"),
								dcc.Dropdown(
									id="type-filter",
									options=[{"label": avocado_type.title(), "value": avocado_type} for avocado_type in avocado_types],
									value="organic",
									clearable=False,
									searchable=False,
									className="mb-3",
								),
							], md=4),
							dbc.Col([
								html.Label("Date Range", className="fw-bold text-primary mb-2"),
								dcc.DatePickerRange(
									id="date-range",
									min_date_allowed=data["Date"].min().date(),
									max_date_allowed=data["Date"].max().date(),
									start_date=data["Date"].min().date(),
									end_date=data["Date"].max().date(),
								),
							], md=4),
						])
					])
				], className="shadow-sm mb-4")
			], width=12)
		]),
		
		# Charts
		dbc.Row([
			dbc.Col([
				dbc.Card([
					dbc.CardBody([
						dcc.Graph(
							id="price-chart",
							config={"displayModeBar": False},
							figure={
								"data": [
									{
										"x": data["Date"],
										"y": data["AveragePrice"],
										"type": "scatter",
										"mode": "lines",
										"hovertemplate": "$%{y:.2f}<extra></extra>",
									},
								],
								"layout": {
									"title": {
										"text": "Average Price of Avocados",
										"x": 0.05,
										"xanchor": "left",
									},
									"xaxis": {"fixedrange": True},
									"yaxis": {
										"tickprefix": "$",
										"fixedrange": True,
									},
									"colorway": ["#17b897"],
								},
							},
						),
					])
				], className="shadow-sm mb-4")
			], md=12)
		]),
		
		dbc.Row([
			dbc.Col([
				dbc.Card([
					dbc.CardBody([
						dcc.Graph(
							id="volume-chart",
							config={"displayModeBar": False},
							figure={
								"data": [
									{
										"x": data["Date"],
										"y": data["Total Volume"],
										"type": "lines",
									},
								],
								"layout": {
									"title": {
										"text": "Avocados Sold",
										"x": 0.05,
										"xanchor": "left",
									},
									"xaxis": {"fixedrange": True},
									"yaxis": {"fixedrange": True},
									"colorway": ["#E12D39"],
								},
							},
						),
					])
				], className="shadow-sm mb-4")
			], md=12)
		]),
	], fluid=True, className="px-4")