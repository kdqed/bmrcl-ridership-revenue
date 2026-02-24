import base64

my_logo = base64.b64encode(open('logo-dark.png', 'rb').read())
my_logo_b64 = 'data:image/png;base64,{}'.format(my_logo.decode())

def brand_fig(fig, title):
    fig.update_layout(
        title_text = title,
        title_x = 0.11, title_y = 0.9,
        title_yanchor = 'top',
        title_font_family = 'JetBrainsMono Nerd Font',
        title_font_weight = 500,
        title_font_size = 16,
        legend_title_font_size = 12,
        font = dict(
            family = "JetBrainsMono Nerd Font",
            size = 12,
        ),
        margin=dict(t=80, b=140),
    )

    fig.add_annotation(
        xref="paper", yref="paper",
        yanchor='top',
        x=0.1, y=-0.30,
        text='© Karthik Devan (kdqed.com)',
        showarrow=False,
        font=dict(
            family='JetBrainsMono Nerd Font',
            size=16,
        )
    )

    fig.layout.images = [dict(
        xref="paper", yref="paper",
        source=my_logo_b64,
        x=0.0, y=-0.285,
        sizex=0.1, sizey=0.1,
        xanchor="left", yanchor="top"
    )]



