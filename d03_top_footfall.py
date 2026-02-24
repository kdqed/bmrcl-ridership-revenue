import pandas as pd


df = pd.read_parquet('stationpair-hourly-enhanced.parquet')

origin_group = df.groupby('Origin Station')[['Ridership']].sum().reset_index().sort_values(by="Ridership", ascending=False)
dest_group = df.groupby('Destination Station')[['Ridership']].sum().reset_index().sort_values(by="Ridership", ascending=False)

md_content = origin_group.head(10).to_markdown(index=False)
with open('tables/top_origins.md', 'w') as f:
    f.write(md_content)
    f.close()

md_content = dest_group.head(10).to_markdown(index=False)
with open('tables/top_destinations.md', 'w') as f:
    f.write(md_content)
    f.close()


