#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import plotly.express as px
import ipywidgets as widgets
from IPython.display import display

# Load dataset
df = pd.read_csv("titanic.csv")

# Dropdown filter
gender_dropdown = widgets.Dropdown(
    options=['All'] + list(df['Sex'].unique()),
    value='All',
    description='Gender:'
)

def update_dashboard(change):
    if gender_dropdown.value == 'All':
        filtered_df = df
    else:
        filtered_df = df[df['Sex'] == gender_dropdown.value]

    # KPIs
    print("Total Passengers:", len(filtered_df))
    print("Survived:", filtered_df['Survived'].sum())

    # Charts
    fig1 = px.pie(
        filtered_df,
        names='Survived',
        title='Survival Distribution'
    )
    fig1.show()

    fig2 = px.histogram(
        filtered_df,
        x='Age',
        color='Survived',
        title='Age Distribution'
    )
    fig2.show()

gender_dropdown.observe(update_dashboard, names='value')

display(gender_dropdown)
update_dashboard(None)


# In[2]:


get_ipython().system('pip install plotly ipywidgets')


# In[3]:


get_ipython().system('pip install jupyter-dash dash')


# In[5]:


from dash import Dash, dcc, html

app = Dash(__name__)


# In[6]:


app.run(jupyter_mode="inline")


# In[7]:


app.run(jupyter_mode="external")


# In[8]:


import plotly.express as px

fig = px.histogram(df, x="Age")
fig.show()


# In[ ]:




