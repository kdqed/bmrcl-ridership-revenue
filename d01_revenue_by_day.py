from datetime import datetime

import pandas as pd

import plotly.graph_objects as go
from plotly.subplots import make_subplots


from brand_fig import brand_fig


def date_to_label(date_str):
    d = datetime(*(map(int, date_str.split('-'))))
    return d.strftime("%a %d")
    
df = pd.read_parquet('stationpair-hourly-enhanced.parquet')


st_group = df.groupby('Date')[['Ridership']].sum().reset_index()
# st_group['Avg Ridership'] = st_group.apply(lambda x: round(x['Ridership'] / weekday_list.count(x['Weekday'])), axis=1)

print(st_group)

fig = make_subplots(specs=[[{"secondary_y": True}]])



fig.add_trace(
    go.Scatter(x=st_group['Date'], y=st_group['Ridership'], name="Ridership"),
    secondary_y=False,
)

fig.update_layout(
    title_text=""
)

# Set x-axis title
fig.update_xaxes(
    title_text="Date (August 2025) ->",
    tickvals = list(st_group['Date']),
    ticktext = list(map(lambda x: date_to_label(x), st_group['Date'])),
)

# Set y-axes titles
fig.update_yaxes(title_text="Ridership ->", secondary_y=False, range=[0, None])

brand_fig(fig, 'BMRCL Ridership vs. Date')

fig.write_image('figs/dates.png')


