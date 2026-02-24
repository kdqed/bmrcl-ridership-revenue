import pandas as pd

import plotly.graph_objects as go
from plotly.subplots import make_subplots


from brand_fig import brand_fig


df = pd.read_parquet('stationpair-hourly-enhanced.parquet')


st_group = df.groupby('Hour')[['Ridership']].sum().reset_index()

print(st_group)

fig = make_subplots(specs=[[{"secondary_y": True}]])



fig.add_trace(
    go.Scatter(x=st_group['Hour'], y=st_group['Ridership'], name="Ridership"),
    secondary_y=False,
)

# Set x-axis title
fig.update_xaxes(
    title_text="Hour ->",
)

# Set y-axes titles
fig.update_yaxes(title_text="Ridership ->", secondary_y=False, range=[0, None])

brand_fig(fig, 'BMRCL Ridership vs. Hour')

fig.write_image('figs/hour.png')


