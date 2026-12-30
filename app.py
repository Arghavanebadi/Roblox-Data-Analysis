import streamlit as st
import pandas as pd
import plotly.express as px
st.set_page_config(layout='wide')
@st.cache_data
def load():
    return pd.read_csv('clean.csv')
st.title('Roblox | ارغوان عبادی — ST014')
try:
    data = load()
except FileNotFoundError:
    st.error('فایل clean.csv را کنار برنامه قرار دهید.')
    st.stop()
minimum = st.sidebar.slider('حداقل امتیاز',0,100,0)
d = data[data.rating >= minimum]
if d.empty:
    st.warning('حداقل امتیاز را پایین‌تر بیاورید.')
    st.stop()
st.write('تعداد ردیف‌ها',len(d))
a,b,c = st.tabs(['بازدید و علاقه‌مندی','توزیع و مقایسه','جدول کل فایل'])
with a:
    st.plotly_chart(px.scatter(d,x='visits',y='favourites',hover_name='name'),use_container_width=True)
    if len(d)>1: st.write('همبستگی',d.visits.corr(d.favourites))
with b:
    key = st.selectbox('شاخص',['visits','favourites'])
    st.write('میانگین',d[key].mean())
    st.plotly_chart(px.histogram(d,x=key).add_vline(x=d[key].mean()),use_container_width=True)
    st.dataframe(d.sort_values(key).iloc[[0,-1]])
    top=d.nlargest(5,'visits').set_index('name')[['visits','favourites']]
    st.dataframe(top)
    st.plotly_chart(px.bar(top/top.max()*100,barmode='group',title='Top visits: % of each maximum'),use_container_width=True)
with c:
    st.dataframe(pd.read_csv('summary.csv',index_col=0))