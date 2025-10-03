import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib as mlt
import numpy as np


# 1
df = pd.read_csv('medical_examination.csv')

# 2
df['overweight'] = (df['weight']/((df['height']/100)**2) > 25).astype(int)

# 3
df['cholesterol'] = df['cholesterol'].map(lambda x: 0 if x == 1 else 1)
df['gluc'] = df['gluc'].map(lambda x: 0 if x == 1 else 1)


# 4
def draw_cat_plot():
    # 5
    df_cat = df.melt(
        id_vars='id',        
        value_vars=['cardio','active','alco','cholesterol','gluc','overweight','smoke'],
        var_name='variable',
        value_name='value'        
        )
   
    
    # 6
    df_cat = df_cat.pivot(
        index='id',
        columns='variable',
        values='value', 
        )
    
    df_cat_one = df_cat[df_cat['cardio']==1].sum().reset_index()
    df_cat_zero = df_cat[df_cat['cardio']==0].sum().reset_index()

    total_zeros = df_cat[df_cat['cardio']==0]['cardio'].count()
    total_ones = df_cat[df_cat['cardio']==1]['cardio'].count()
    
    df_cat_one = df_cat_one[df_cat_one['variable'] != 'cardio']
    df_cat_zero = df_cat_zero[df_cat_zero['variable'] != 'cardio']


    df_cat_one['zero'] = total_ones - df_cat_one[0]
    df_cat_zero['zero'] = total_zeros - df_cat_zero[0]

    df_cat_one = df_cat_one.rename(columns={0:'one'})
    df_cat_zero = df_cat_zero.rename(columns={0:'one'})
    
    # bar_width = 0.4
    # fig, ax = plt.subplots(1,2,figsize=(12, 6))

    # ax[1].bar(df_cat_one['variable'],df_cat_one['zero'],width=bar_width,label='0',color='blue')
    # ax[1].bar([pos + bar_width for pos  in  range(len(df_cat_one['variable']))],df_cat_one[0],width=bar_width,label='1',color='orange')
    # ax[1].set_xlabel('variable')
    # ax[1].set_ylabel('value')
    # ax[1].set_title('cardio = 1')
    
    # ax[0].bar(df_cat_zero['variable'],df_cat_zero['zero'],width=bar_width,label='0',color='blue')
    # ax[0].bar([pos + bar_width for pos  in  range(len(df_cat_zero['variable']))],df_cat_zero[0],width=bar_width,label='1',color='orange')
    # ax[0].set_xlabel('variable')
    # ax[0].set_ylabel('value')
    # ax[0].set_title('cardio = 0')

    # plt.show()
    
    #7

    fig, ax = plt.subplots(1,2,figsize=(12, 6))

    df_cat_zero_melted = df_cat_zero.melt(
                                    id_vars='variable',
                                    value_vars= ['zero','one'],
                                    var_name='cardio',
                                    value_name='total'
                                )
       
    df_cat_one_melted = df_cat_one.melt(
                                    id_vars='variable',
                                    value_vars= ['zero','one'],
                                    var_name='cardio',
                                    value_name='total'
                                )
    
    cat_plot1 = sns.barplot(
        df_cat_zero_melted,
        
        x='variable',
        y='total',
        hue='cardio',
        legend=False,
               
        ax=ax[0],
        )
    # bars = [p for p in cat_plot1.patches if isinstance(p, plt.Rectangle) and p.get_x() != 0]
    # num_bars = len(bars)
    # print(f"Filtered bar count: {num_bars}")
    
    ax[0].set_title('Cardio = 0')
    
    cat_plot2 = sns.barplot(
        df_cat_one_melted,
        x='variable',
        y='total',
        hue='cardio',
        ax=ax[1],
        legend=False,
        )  
    
    ax[1].set_title('Cardio = 1') 
    
    cat_plot1.bar = None
    obs = [vars(rect)['_label'] for rect in cat_plot1.get_children() if isinstance(rect, mlt.patches.Rectangle)]
    #print(obs)
    #print(len([rect for rect in cat_plot1.get_children() if isinstance(rect, mlt.patches.Rectangle)]))
    
    
    # 8
    fig = fig


    # 9
    fig.savefig('catplot.png')
    return fig

draw_cat_plot()

# 10
def draw_heat_map():
    # 11
    
    df_heat = df[        
            (df['ap_lo'] <= df['ap_hi']) &
            (df['height'] >= df['height'].quantile(0.025)) &
            (df['height'] <= df['height'].quantile(0.975)) &
            (df['weight'] >= df['weight'].quantile(0.025)) &
            (df['weight'] <= df['weight'].quantile(0.975))           
    ]

    # 12
    corr = df_heat = df_heat.select_dtypes(include=["number"]).corr()

    #corr = corr.drop(index=['id'],columns=['id'])

    #corr = corr.map(lambda x: 0 if x == 1 else x)

    # 13
    mask = pd.DataFrame(np.tril(corr),index=corr.index,columns=corr.columns)
   
    
    # 14
    fig, ax = plt.subplots(1,figsize=(12, 6))

    # 15

    sns.heatmap(mask[(mask != 0) & (mask != 1)],cmap='Reds',annot=True,fmt=".1f")

    # 16
    fig.savefig('heatmap.png')
    return fig
draw_heat_map()
