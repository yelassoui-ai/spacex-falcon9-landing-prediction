# Import required libraries
import pandas as pd
import dash
from dash import html
from dash import dcc
from dash.dependencies import Input, Output
import plotly.express as px

# Read the SpaceX launch data into a pandas dataframe
spacex_df = pd.read_csv("spacex_launch_dash.csv")
max_payload = spacex_df['Payload Mass (kg)'].max()
min_payload = spacex_df['Payload Mass (kg)'].min()

# Build the dropdown options: one "All Sites" option + one per launch site
site_options = [{'label': 'All Sites', 'value': 'ALL'}] + [
    {'label': site, 'value': site} for site in sorted(spacex_df['Launch Site'].unique())
]

# Create a dash application
app = dash.Dash(__name__)

# Create an app layout
app.layout = html.Div(children=[
    html.H1('SpaceX Launch Records Dashboard',
            style={'textAlign': 'center', 'color': '#503D36', 'font-size': 40}),

    # TASK 1: Dropdown to select a launch site (default = all sites)
    dcc.Dropdown(
        id='site-dropdown',
        options=site_options,
        value='ALL',
        placeholder='Select a Launch Site here',
        searchable=True,
    ),
    html.Br(),

    # TASK 2: Pie chart (filled by the first callback)
    html.Div(dcc.Graph(id='success-pie-chart')),
    html.Br(),

    html.P("Payload range (Kg):"),
    # TASK 3: Range slider to select a payload range
    dcc.RangeSlider(
        id='payload-slider',
        min=0, max=10000, step=1000,
        marks={i: str(i) for i in range(0, 10001, 2500)},
        value=[min_payload, max_payload],
    ),

    # TASK 4: Scatter chart (filled by the second callback)
    html.Div(dcc.Graph(id='success-payload-scatter-chart')),
])


# TASK 2: site-dropdown -> success-pie-chart
@app.callback(
    Output(component_id='success-pie-chart', component_property='figure'),
    Input(component_id='site-dropdown', component_property='value'),
)
def get_pie_chart(entered_site):
    if entered_site == 'ALL':
        # Total successful launches per site (class is 1 for success, so summing counts successes)
        fig = px.pie(spacex_df, values='class', names='Launch Site',
                     title='Total Successful Launches by Site')
    else:
        # Success vs. failure counts for the selected site
        site_df = spacex_df[spacex_df['Launch Site'] == entered_site]
        counts = site_df['class'].value_counts().reset_index()
        counts.columns = ['class', 'count']
        counts['outcome'] = counts['class'].map({1: 'Success', 0: 'Failure'})
        fig = px.pie(counts, values='count', names='outcome',
                     title=f'Success vs. Failed Launches for {entered_site}')
    return fig


# TASK 4: site-dropdown + payload-slider -> success-payload-scatter-chart
@app.callback(
    Output(component_id='success-payload-scatter-chart', component_property='figure'),
    [Input(component_id='site-dropdown', component_property='value'),
     Input(component_id='payload-slider', component_property='value')],
)
def get_scatter_chart(entered_site, payload_range):
    low, high = payload_range
    mask = spacex_df['Payload Mass (kg)'].between(low, high)
    filtered_df = spacex_df[mask]

    if entered_site == 'ALL':
        title = 'Payload vs. Launch Outcome for All Sites'
    else:
        filtered_df = filtered_df[filtered_df['Launch Site'] == entered_site]
        title = f'Payload vs. Launch Outcome for {entered_site}'

    fig = px.scatter(filtered_df, x='Payload Mass (kg)', y='class',
                     color='Booster Version Category', title=title)
    return fig


# Run the app
if __name__ == '__main__':
    app.run()