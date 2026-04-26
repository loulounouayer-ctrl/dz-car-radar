import streamlit as st
import pandas as pd
import plotly.express as px
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from io import BytesIO

# 1. إعدادات الصفحة
st.set_page_config(page_title="رادار السيارات | VIP", page_icon="🏎️", layout="wide")

# 2. وظيفة إنشاء ملف الوورد
def generate_word_report(dataframe):
    doc = Document()
    doc.add_heading('📋 تقرير السيارات المفلترة', level=1).alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph(f"عدد السيارات: {len(dataframe)}")
    available_cols = [col for col in ['اسم السيارة', 'سنة الصنع', 'السعر'] if col in dataframe.columns]
    if available_cols and not dataframe.empty:
        table = doc.add_table(rows=1, cols=len(available_cols))
        table.style = 'Table Grid'
        for i, col in enumerate(available_cols):
            table.rows[0].cells[i].text = col
        for _, row in dataframe.iterrows():
            row_cells = table.add_row().cells
            for i, col in enumerate(available_cols):
                row_cells[i].text = str(row[col])
    buffer = BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer

# 3. تحميل البيانات
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("dz_cars_cleaned.csv", sep=None, engine='python', encoding='utf-8-sig', on_bad_lines='skip')
        df.columns = df.columns.str.strip()
        if 'سنة الصنع' in df.columns:
            df['سنة رقمية'] = pd.to_numeric(df['سنة الصنع'], errors='coerce')
        if 'اسم السيارة' in df.columns:
            df['الماركة'] = df['اسم السيارة'].str.split().str[0].str.upper()
        return df
    except:
        return pd.DataFrame()

df = load_data()

# 4. التنسيق الجمالي الاحترافي (مع التأثيرات الحركية Animations)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;900&display=swap');
    html, body, [class*="css"] { font-family: 'Tajawal', sans-serif; direction: rtl; text-align: right; }
    
    .block-container { padding-top: 2rem !important; padding-left: 2rem !important; padding-right: 2rem !important; max-width: 100% !important; }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* 🎬 تأثيرات الحركة (Keyframes) */
    @keyframes slideUpFade {
        0% { opacity: 0; transform: translateY(40px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    @keyframes glowEffect {
        0% { box-shadow: 0 4px 15px rgba(233, 69, 96, 0.2); }
        50% { box-shadow: 0 4px 25px rgba(233, 69, 96, 0.6); }
        100% { box-shadow: 0 4px 15px rgba(233, 69, 96, 0.2); }
    }
    
    .stTabs [data-baseweb="tab-list"] { gap: 8px; background-color: transparent; padding-bottom: 5px; }
    .stTabs [data-baseweb="tab"] { background-color: #161625; border-radius: 8px; padding: 10px 25px; color: #a0a0b5; border: 1px solid #2d2d44; transition: all 0.3s ease; }
    .stTabs [data-baseweb="tab"]:hover { border-color: #e94560; color: #fff; }
    .stTabs [aria-selected="true"] { background-color: #e94560 !important; color: white !important; border-color: #e94560 !important; font-weight: 900; animation: glowEffect 2s infinite; }

    /* 🎬 تطبيق الحركة على البطاقات الإحصائية */
    .custom-metric-card {
        background: linear-gradient(145deg, #161625, #1e1e32);
        padding: 20px 15px;
        border-radius: 15px;
        border-right: 5px solid #e94560;
        box-shadow: 0 5px 15px rgba(0,0,0,0.3);
        text-align: center;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        margin-bottom: 20px;
        height: 120px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        animation: slideUpFade 0.6s ease-out forwards; /* هنا الحركة */
    }
    .custom-metric-card:hover { transform: translateY(-5px) scale(1.02); box-shadow: 0 8px 25px rgba(233, 69, 96, 0.4); }
    .metric-title { color: #a0a0b5; font-size: 1rem; font-weight: 500; margin-bottom: 5px; }
    .metric-value { color: #e94560; font-size: 1.5rem; font-weight: 900; direction: ltr; word-wrap: break-word; }

    /* 🎬 تطبيق الحركة على بطاقات السيارات */
    .vip-card { 
        background: linear-gradient(145deg, #1e1e32, #1a1a2e); 
        border: 1px solid #2d2d44; 
        padding: 15px; 
        border-radius: 15px; 
        text-align: center; 
        margin-bottom: 25px; 
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275); 
        box-shadow: 0 10px 20px rgba(0,0,0,0.2);
        animation: slideUpFade 0.8s ease-out forwards; /* هنا الحركة */
    }
    .vip-card:hover { transform: translateY(-12px) scale(1.03); border-color: #e94560; box-shadow: 0 15px 35px rgba(233, 69, 96, 0.4); z-index: 10; }
    .vip-card img { border-radius: 10px; width: 100%; height: 220px; object-fit: cover; margin-bottom: 15px; transition: transform 0.5s ease; }
    .vip-card:hover img { transform: scale(1.05); }
    .vip-title { font-size: 1.1rem; font-weight: 700; color: #ffffff; margin-bottom: 5px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .vip-price { font-size: 1.4rem; font-weight: 900; color: #e94560; margin: 10px 0; background: #2d2d44; padding: 5px; border-radius: 8px; transition: color 0.3s ease; }
    .vip-card:hover .vip-price { color: #ffffff; background: #e94560; }
    .vip-btn { display: block; width: 100%; padding: 10px; background: #e94560; color: white !important; text-decoration: none; border-radius: 8px; font-weight: bold; transition: background 0.3s; text-align: center; }
    .vip-btn:hover { background: #ff5773; text-decoration: none; }
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align: center; color: white; margin-bottom: 30px; animation: slideUpFade 0.5s ease-out;'>🏎️ رادار سوق السيارات | <span style='color: #e94560;'>VIP Dashboard</span></h1>", unsafe_allow_html=True)

if df.empty:
    st.error("❌ لم يتم العثور على بيانات. قم بتشغيل السكرايبر أولاً.")
else:
    with st.sidebar:
        st.markdown("<h2 style='text-align: center;'>🔍 فلاتر البحث</h2>", unsafe_allow_html=True)
        st.markdown("---")
        search = st.text_input("بحث عن موديل (مثال: Geely):")
        min_y = int(df['سنة رقمية'].min()) if not df['سنة رقمية'].isna().all() else 2000
        max_y = int(df['سنة رقمية'].max()) if not df['سنة رقمية'].isna().all() else 2026
        years = st.slider("اختر نطاق السنوات:", min_y, max_y, (min_y, max_y))

    filtered = df[((df['سنة رقمية'] >= years[0]) & (df['سنة رقمية'] <= years[1])) | (df['سنة رقمية'].isna())]
    if search:
        filtered = filtered[filtered['اسم السيارة'].str.contains(search, case=False, na=False)]

    tab1, tab2, tab3 = st.tabs(["🖼️ صالة العرض", "📊 التحليلات والإحصائيات", "📑 قاعدة البيانات"])

    with tab1:
        st.markdown("<br>", unsafe_allow_html=True)
        if not filtered.empty:
            cols = st.columns(4)
            for index, row in filtered.iterrows():
                with cols[index % 4]:
                    car_name = row.get('اسم السيارة', 'غير معروف')
                    car_price = row.get('السعر', 'غير محدد')
                    car_link = row.get('الرابط', '#')
                    img_src = row.get('رابط الصورة', '')
                    if pd.isna(img_src) or str(img_src).strip() == "":
                        img_src = "https://via.placeholder.com/400x250/1a1a2e/e94560?text=لا+توجد+صورة"

                    # إضافة تأخير بسيط لكل بطاقة لتبدو وكأنها تظهر بتسلسل (Staggered Animation)
                    delay = (index % 4) * 0.1
                    st.markdown(f"""
                    <div class="vip-card" style="animation-delay: {delay}s;">
                        <img src="{img_src}" alt="صورة السيارة">
                        <div class="vip-title" title="{car_name}">{car_name}</div>
                        <div class="vip-price">{car_price}</div>
                        <a href="{car_link}" target="_blank" class="vip-btn">🔗 عرض التفاصيل</a>
                    </div>
                    """, unsafe_allow_html=True)
        else:
            st.warning("لا توجد سيارات تطابق بحثك حالياً.")

    with tab2:
        st.markdown("<br>", unsafe_allow_html=True)
        right_col, left_col = st.columns([1, 2.5])
        
        with right_col:
            st.markdown(f"""
            <div class="custom-metric-card" style="animation-delay: 0.1s;">
                <div class="metric-title">إجمالي السيارات المتاحة</div>
                <div class="metric-value">{len(filtered)}</div>
            </div>
            """, unsafe_allow_html=True)

            top_brand = filtered['الماركة'].value_counts().idxmax() if (not filtered.empty and 'الماركة' in filtered.columns) else "-"
            st.markdown(f"""
            <div class="custom-metric-card" title="{top_brand}" style="animation-delay: 0.2s;">
                <div class="metric-title">الماركة المهيمنة</div>
                <div class="metric-value">{top_brand}</div>
            </div>
            """, unsafe_allow_html=True)

            avg_year = int(filtered['سنة رقمية'].mean()) if (not filtered.empty and not filtered['سنة رقمية'].isna().all()) else "-"
            st.markdown(f"""
            <div class="custom-metric-card" style="animation-delay: 0.3s;">
                <div class="metric-title">متوسط الموديل (السنة)</div>
                <div class="metric-value">{avg_year}</div>
            </div>
            """, unsafe_allow_html=True)
            
        with left_col:
            if not filtered.empty and 'الماركة' in filtered.columns:
                st.markdown("<h3 style='text-align: center; color: white; animation: slideUpFade 0.5s ease-out;'>📈 توزيع السيارات حسب الماركة</h3>", unsafe_allow_html=True)
                fig = px.bar(filtered['الماركة'].value_counts().head(10), color_discrete_sequence=['#e94560'])
                
                # تحديث تأثيرات الرسم البياني (Hover Animation)
                fig.update_traces(
                    marker_line_color='#ffffff',
                    marker_line_width=1.5,
                    opacity=0.9,
                    hovertemplate='<b>%{x}</b><br>العدد: %{y}<extra></extra>'
                )
                
                fig.update_layout(
                    plot_bgcolor='rgba(0,0,0,0)', 
                    paper_bgcolor='rgba(0,0,0,0)', 
                    font_color='white', 
                    margin=dict(l=0, r=0, t=20, b=0),
                    xaxis_title="", 
                    yaxis_title="عدد السيارات",
                    hovermode="x unified",
                    hoverlabel=dict(bgcolor="#1e1e32", font_size=14, font_family="Tajawal")
                )
                st.plotly_chart(fig, use_container_width=True)

    with tab3:
        st.markdown("<br>", unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            st.download_button("💾 تحميل البيانات (Excel)", filtered.to_csv(index=False).encode('utf-8-sig'), "data.csv", use_container_width=True)
        with c2:
            st.download_button("📄 تحميل التقرير (Word)", generate_word_report(filtered), "Report.docx", use_container_width=True)
            
        st.markdown("<br>", unsafe_allow_html=True)
        
        cols_to_show = [c for c in ['اسم السيارة', 'سنة الصنع', 'السعر', 'الرابط'] if c in filtered.columns]
        st.dataframe(
            filtered[cols_to_show],
            column_config={"الرابط": st.column_config.LinkColumn("رابط الإعلان")},
            hide_index=True, 
            width="stretch" 
        )