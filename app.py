from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title='Roblox | تحلیل بازی‌ها', layout='wide')
st.markdown('''<style>
h1, h2, h3, [data-testid="stMarkdownContainer"] p, [data-testid="stCaptionContainer"] {direction:rtl;text-align:right}
[data-testid="stMetric"] {border:1px solid #94a3b855; border-top:4px solid #128780; border-radius:10px; padding:12px 16px;}
[data-testid="stMetricValue"] {font-size:1.55rem;}
</style>''', unsafe_allow_html=True)

folder = Path(__file__).resolve().parent
labels = {'name':'نام بازی', 'visits':'بازدید', 'favourites':'علاقه‌مندی',
          'active':'بازیکنان فعال', 'rating':'امتیاز (%)'}

@st.cache_data
def load_data():
    return pd.read_csv(folder / 'clean.csv')

st.title('تحلیل بازی‌های Roblox')
st.caption('ارغوان عبادی | ST014')
try:
    data = load_data()
except FileNotFoundError:
    st.error('فایل clean.csv را کنار app.py قرار دهید.')
    st.stop()

st.sidebar.header('فیلتر بازی‌ها')
minimum = st.sidebar.slider('حداقل امتیاز (%)', 0, 100, 0)
search = st.sidebar.text_input('جست‌وجوی نام بازی').strip()
d = data[data.rating >= minimum]
if search:
    d = d[d.name.str.contains(search, case=False, regex=False, na=False)]
st.sidebar.caption(f'{len(d):,} ردیف از {len(data):,} ردیف')
if d.empty:
    st.warning('نتیجه‌ای پیدا نشد. نام بازی را پاک کنید یا حداقل امتیاز را کاهش دهید.')
    st.stop()

a, b, c = st.columns(3)
a.metric('تعداد ردیف‌ها', f'{len(d):,}')
b.metric('میانگین امتیاز', f'{d.rating.mean():.1f}%')
c.metric('میانه بازدید', f'{d.visits.median():,.0f}')

ranking, relation, table = st.tabs(['مقایسه بازی‌ها', 'بازدید و علاقه‌مندی', 'جدول داده‌ها'])
with ranking:
    key = st.selectbox('شاخص مقایسه', ['visits', 'favourites', 'active'], format_func=labels.get)
    top = d.nlargest(5, key).sort_values(key)
    st.subheader(f'بیشترین {labels[key]}')
    # رتبه را کنار نام می‌گذاریم تا بازی‌های هم‌نام با هم جمع نشوند.
    top['game'] = top['rank'].astype(str) + '  ' + top.name
    fig = px.bar(top, x=key, y='game', orientation='h', labels=labels,
                 color_discrete_sequence=['#128780'], text=key)
    fig.update_traces(texttemplate='%{text:.3s}', textposition='outside', cliponaxis=False)
    fig.update_layout(yaxis_title=None, height=315, margin=dict(t=15,b=20,r=65,l=10))
    st.plotly_chart(fig, use_container_width=True)
    st.caption(f'میانگین {labels[key]} در کل ردیف‌های انتخاب‌شده: {d[key].mean():,.0f}')
    with st.expander('توزیع مقادیر و میانگین'):
        hist = px.histogram(d, x=key, nbins=30, labels=labels, color_discrete_sequence=['#128780'])
        hist.add_vline(x=d[key].mean(), line_dash='dash', line_color='#e58c33')
        hist.update_layout(yaxis_title='تعداد ردیف‌ها', height=310, margin=dict(t=15))
        st.plotly_chart(hist, use_container_width=True)
        st.caption('خط نارنجی میانگین را نشان می‌دهد.')

with relation:
    if d.visits.nunique() > 1 and d.favourites.nunique() > 1:
        r = d.visits.corr(d.favourites)
        st.write(f'ضریب همبستگی پیرسون در داده‌های انتخاب‌شده: {r:.3f}')
    else:
        st.info('برای محاسبه همبستگی، هر دو ستون باید دست‌کم دو مقدار متفاوت داشته باشند.')
    fig = px.scatter(d, x='visits', y='favourites', hover_name='name', labels=labels,
                     color_discrete_sequence=['#128780'], opacity=0.65)
    fig.update_layout(margin=dict(t=15))
    st.plotly_chart(fig, use_container_width=True)

with table:
    st.subheader('نتایج فیلترشده')
    st.dataframe(d[list(labels)].rename(columns=labels), use_container_width=True)
    with st.expander('خلاصه آماری کل داده‌ها (بدون فیلتر)'):
        try:
            st.dataframe(pd.read_csv(folder / 'summary.csv', index_col=0), use_container_width=True)
        except FileNotFoundError:
            st.warning('برای نمایش خلاصه، فایل summary.csv را کنار برنامه بگذارید.')
