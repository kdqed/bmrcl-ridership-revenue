import pandas as pd

import plotly.graph_objects as go
from plotly.subplots import make_subplots


from brand_fig import brand_fig


df = pd.read_parquet('stationpair-hourly-enhanced.parquet')


st_group = df.groupby('Travelled Stations')[['Ridership', 'Revenue']].sum().reset_index()
ridership_sum = st_group['Ridership'].sum()
revenue_sum = st_group['Revenue'].sum()

st_group['Ridership Share'] = round(100 * st_group['Ridership'] / ridership_sum, 1)
st_group['Revenue Share'] = round(100 * st_group['Revenue'] / revenue_sum, 1)

fig = make_subplots(specs=[[{"secondary_y": True}]])



fig.add_trace(
    go.Scatter(x=st_group['Travelled Stations'], y=st_group['Ridership'], name="Ridership"),
    secondary_y=False,
)

fig.add_trace(
    go.Scatter(x=st_group['Travelled Stations'], y=st_group['Revenue'], name="Revenue"),
    secondary_y=True,
)

# Set x-axis title
fig.update_xaxes(title_text="No. of Stations ->")

# Set y-axes titles
fig.update_yaxes(title_text="Ridership ->", secondary_y=False)
fig.update_yaxes(title_text="Revenue ->", secondary_y=True)

brand_fig(fig, 'BMRCL Ridership/Revenue vs. No. of Stations')

fig.write_image('figs/no_of_stations.png')


