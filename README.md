# Roblox Games | Visits and Favourites

[فارسی](#fa) · [Notebook](Roblox14.ipynb) · [Persian report](Report14.pdf) · [Summary statistics](summary.csv)

**Do the most visited games also have the most favourites?** I explored this question using a snapshot of Roblox game statistics. Visits count visits, not unique players. Favourites are separate from likes.

## Findings

- Brookhaven RP led in visits (55,635,148,446). Among the five most visited games, Adopt Me! led in favourites (26,994,071). Across the full cleaned dataset, Livetopia led in favourites (27,971,083).
- Visits and favourites had a positive Pearson correlation (r = 0.566). This does not establish causation.
- The five most visited games accounted for 29.2% of recorded visits. Median visits (88.8 million) were much lower than mean visits (618.7 million), so the median better describes a typical record.

## Data and approach

Source: [Roblox Games Dataset by biggiefats on Kaggle](https://www.kaggle.com/datasets/biggiefats/roblox-games-dataset). The snapshot used here contains 1,000 rows and 8 columns. I parsed thousands separators, checked missing values and removed 20 exact duplicate rows. No values were missing. I kept records with matching names but different statistics, so the 980 remaining rows should not be interpreted as 980 verified distinct games.

I used pandas and NumPy for analysis, Matplotlib and Seaborn for plots, and Streamlit and Plotly for an optional dashboard. I kept extreme values because high counts alone do not prove an error. The notebook uses logarithmic axes for selected plots, not for the reported means or correlation. The sample may not represent all Roblox games, and cumulative visits may depend on game age.

## Run locally

1. Download the dataset from Kaggle and extract `roblox_games.csv` into the project folder. A different version may produce different results. The written interpretations refer to the original snapshot.
2. From that folder, run:

```bash
python -m pip install -r requirements.txt
jupyter notebook Roblox14.ipynb
```

3. Choose **Run All** to generate `clean.csv` and `summary.csv`. To open the optional dashboard, run:

```bash
python -m streamlit run app.py
```

<a id="fa"></a>

## تحلیل بازدید و علاقه‌مندی در بازی‌های روبلاکس

آیا بازی‌هایی که بیشتر دیده شده‌اند، بیشتر هم به فهرست علاقه‌مندی‌ها اضافه شده‌اند؟ برای پاسخ، داده‌های هشت ستون را بررسی کردم و پس از حذف ۲۰ ردیف کاملاً تکراری، تحلیل را روی ۹۸۰ ردیف انجام دادم. نام‌های یکسان با آمار متفاوت را نگه داشتم، چون نام بازی به‌تنهایی شناسهٔ مطمئنی نیست.

بروک‌هیون بیشترین بازدید را داشت، اما در میان پنج بازی پربازدید، Adopt Me! از نظر علاقه‌مندی اول بود. در کل فایل، Livetopia بیشترین علاقه‌مندی را داشت. ضریب همبستگی بازدید و علاقه‌مندی ۰٫۵۶۶ بود. این عدد رابطهٔ مثبت را نشان می‌دهد، نه علت و معلول.

پنج بازی اول حدود ۲۹٫۲ درصد کل بازدیدها را به خود اختصاص دادند. به همین دلیل برای توصیف یک ردیف معمولی، علاوه بر میانگین، میانه را هم گزارش کردم. نتایج مربوط به نسخهٔ بررسی‌شده‌اند و آمار زندهٔ روبلاکس نیستند.

برای اجرای پروژه، فایل داده را از لینک بالا دانلود کنید و کنار دفترچه قرار دهید. سپس دستورهای بخش اجرا را به‌ترتیب انجام دهید. توضیحات دفترچه و گزارش به زبان فارسی هستند.
