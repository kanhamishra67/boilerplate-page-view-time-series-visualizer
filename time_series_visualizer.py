import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates=['date'], index_col='date')

lower_limit = df['value'].quantile(0.025)
upper_limit = df['value'].quantile(0.975)
# Clean data
df = df[(df['value'] >= lower_limit) & (df['value'] <= upper_limit)]


def draw_line_plot():
    # Draw line plot
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(df.index, df['value'], color='red', linewidth=1)
    ax.set_title('Daily page views of the freeCodeCamp forum')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page views')

    # Save image and return fig (don't change this part)
    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    # Copy and modify data for monthly bar plot
    df_bar = df.copy()
    
    df_bar['year'] = df_bar.index.year
    df_bar['month']= df_bar.index.month
    
    df_bar = df_bar.groupby(['year','month'])['value'].mean
    
    df_bar = df_bar.unstack()

    # Draw bar plot
    fig = df_bar.plot(kind='bar', figsize=(10,6)).figure
    
    ax = fig.gca()
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.legend(title=months)
    fig.tight_layout()
    

    # Save image and return fig (don't change this part)
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    # Draw box plots (using Seaborn)
    fig, axes = plt.subplots(1, 2, figsize=(20, 6))
    
    sns.boxplot(x='year', y='value', data=df_box, ax=axes[0])
    
    sns.boxplot(
        x='year',
        y='value',
        data=df_box,
        order=['jan', 'feb', 'mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
        ax=axes[1]
    )
    
    axes[0].set_title('year-wise boxplot (trend)')
    axes[1].set_title('month-wise boxplot (seasonality)')
    
    axes[0].set_xlable('year')
    axes[1].set_xlable('month')
    
    axes[0].set_ylable('page Views')
    axes[1].set_ylable('page Views')

    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig
