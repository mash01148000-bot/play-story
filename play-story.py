import streamlit as st

# إعدادات الصفحة
st.set_page_config(
    page_title="متجر التطبيقات والألعاب", page_icon="▶️", layout="wide"
)

# تنسيق CSS لإعطاء شكل قريب من Google Play
st.markdown(
    """
<style>
    .app-card {
        background-color: #1e2129;
        padding: 15px;
        border-radius: 15px;
        border: 1px solid #2e3440;
        margin-bottom: 15px;
    }
    .install-btn {
        background-color: #01875f;
        color: white !important;
        padding: 8px 20px;
        border-radius: 8px;
        text-decoration: none;
        font-weight: bold;
        display: inline-block;
        text-align: center;
        width: 100%;
    }
    .install-btn:hover {
        background-color: #00a876;
    }
</style>
""",
    unsafe_allow_html=True,
)

# قاعدة بيانات التطبيقات والألعاب (تقدر تزود عليها براحتك في أي وقت)
APPS_DB = [
    {
        "id": "age_calc",
        "name": "حاسبة العمر الذكية",
        "dev": "تطويرك الشخصي 🚀",
        "category": "مشاريعي",
        "rating": "5.0 ⭐",
        "downloads": "+1K",
        "size": "Web App",
        "icon": "⏳",
        "desc": (
            "تطبيق ذكي لحساب عمرك بدقة بالشهور والأسابيع والأيام والثواني، مع"
            " معرفة الجيل والعد التنازلي لعيد ميلادك."
        ),
        "url": "https://streamlit.app",
    },
    {
        "id": "pubg",
        "name": "PUBG MOBILE",
        "dev": "Level Infinite",
        "category": "ألعاب",
        "rating": "4.4 ⭐",
        "downloads": "+500M",
        "size": "1.2 GB",
        "icon": "🪂",
        "desc": (
            "لعبة الباتل رويال الأشهر عالمياً! انزل إلى ساحة المعركة، اجمع"
            " الأسلحة، وكن الناجي الأخير."
        ),
        "url": (
            "https://google.com"
        ),
    },
    {
        "id": "minecraft",
        "name": "Minecraft",
        "dev": "Mojang",
        "category": "ألعاب",
        "rating": "4.6 ⭐",
        "downloads": "+50M",
        "size": "800 MB",
        "icon": "🟩",
        "desc": (
            "استكشف عوالم لا نهائية وابنِ كل شيء من أبسط المنازل إلى أعظم"
            " القلاع في وضع البقاء أو الإبداع."
        ),
        "url": (
            "https://google.com"
        ),
    },
    {
        "id": "roblox",
        "name": "Roblox",
        "dev": "Roblox Corporation",
        "category": "ألعاب",
        "rating": "4.5 ⭐",
        "downloads": "+500M",
        "size": "160 MB",
        "icon": "🎮",
        "desc": (
            "العب ملايين الألعاب المتنوعة التي صممها مجتمع اللاعبين حول"
            " العالم أو اصنع لعبتك الخاصة."
        ),
        "url": (
            "https://google.com"
        ),
    },
    {
        "id": "whatsapp",
        "name": "WhatsApp Messenger",
        "dev": "WhatsApp LLC",
        "category": "تطبيقات",
        "rating": "4.3 ⭐",
        "downloads": "+5B",
        "size": "45 MB",
        "icon": "💬",
        "desc": (
            "تطبيق مراسلة ومكالمات فيديو وصوت مجاني وبسيط وآمن للتواصل مع"
            " الأهل والأصدقاء."
        ),
        "url": "https://google.com",
    },
    {
        "id": "telegram",
        "name": "Telegram",
        "dev": "Telegram FZ-LLC",
        "category": "تطبيقات",
        "rating": "4.5 ⭐",
        "downloads": "+1B",
        "size": "55 MB",
        "icon": "✈️",
        "desc": (
            "مراسلة سريعة وآمنة مع إمكانية إرسال ملفات كبيرة الحجم والانضمام"
            " لقنوات ومجموعات ضخمة."
        ),
        "url": (
            "https://google.com"
        ),
    },
    {
        "id": "capcut",
        "name": "CapCut - Video Editor",
        "dev": "Bytedance Pte. Ltd.",
        "category": "أدوات",
        "rating": "4.5 ⭐",
        "downloads": "+500M",
        "size": "140 MB",
        "icon": "🎬",
        "desc": (
            "محرر فيديو مجاني وقوي وسهل الاستخدام لصناعة فيديوهات احترافية"
            " وإضافة مؤثرات وفلاتر."
        ),
        "url": "https://google.com",
    },
    {
        "id": "duolingo",
        "name": "Duolingo: تعلم اللغات",
        "dev": "Duolingo",
        "category": "تطبيقات",
        "rating": "4.7 ⭐",
        "downloads": "+500M",
        "size": "65 MB",
        "icon": "🦉",
        "desc": (
            "تعلم الإنجليزية والألمانية والفرنسية وأكثر من 40 لغة بطريقة"
            " تفاعلية ممتعة ومجانية."
        ),
        "url": "https://google.com",
    },
]

# إدارة حالة التنقل (الصفحة الرئيسية أو صفحة تفاصيل التطبيق)
if "selected_app" not in st.session_state:
  st.session_state.selected_app = None

# --- الهيدر وشريط البحث ---
col_logo, col_search = st.columns([1, 2])
with col_logo:
  st.title("▶️ My Play Store")
with col_search:
  search_query = st.text_input(
      "🔍 ابحث عن تطبيقات وألعاب...", placeholder="اكتب اسم اللعبة أو التطبيق هنا"
  )

st.divider()

# --- عرض صفحة تفاصيل التطبيق إذا تم اختياره ---
if st.session_state.selected_app is not None:
  app = st.session_state.selected_app
  if st.button("⬅️ الرجوع للمتجر"):
    st.session_state.selected_app = None
    st.rerun()

  st.markdown("---")
  c1, c2 = st.columns([1, 4])
  with c1:
    st.markdown(
        f"<div style='font-size: 90px; text-align: center;'>{app['icon']}</div>",
        unsafe_allow_html=True,
    )
  with c2:
    st.header(app["name"])
    st.caption(f"المطور: {app['dev']}  |  القسم: {app['category']}")

    m1, m2, m3 = st.columns(3)
    m1.metric("التقييم", app["rating"])
    m2.metric("التحميلات", app["downloads"])
    m3.metric("الحجم", app["size"])

    st.markdown(
        f"<a href='{app['url']}' target='_blank' class='install-btn'>⬇️ تثبيت"
        " / فتح التطبيق (Install)</a>",
        unsafe_allow_html=True,
    )

  st.subheader("📝 لمحة عن هذا التطبيق")
  st.write(app["desc"])

# --- عرض الصفحة الرئيسية للمتجر ---
else:
  # فلترة بالبحث
  filtered_apps = [
      a
      for a in APPS_DB
      if search_query.lower() in a["name"].lower()
      or search_query.lower() in a["desc"].lower()
  ]

  # تبويبات الأقسام
  tab_all, tab_my, tab_games, tab_apps, tab_tools = st.tabs(
      ["🏠 الكل", "🚀 مشاريعي", "🎮 ألعاب", "📱 تطبيقات", "🛠️ أدوات"]
  )

  def render_apps_grid(apps_list):
    if not apps_list:
      st.info("لم يتم العثور على تطبيقات مطابقة لبحثك.")
      return
    cols = st.columns(3)
    for idx, app in enumerate(apps_list):
      with cols[idx % 3]:
        with st.container(border=True):
          st.markdown(f"### {app['icon']} {app['name']}")
          st.caption(f"{app['dev']} • {app['rating']} • {app['size']}")
          st.write(app["desc"][:70] + "...")
          if st.button("عرض التفاصيل والتثبيت", key=f"btn_{app['id']}"):
            st.session_state.selected_app = app
            st.rerun()

  with tab_all:
    render_apps_grid(filtered_apps)
  with tab_my:
    render_apps_grid([a for a in filtered_apps if a["category"] == "مشاريعي"])
  with tab_games:
    render_apps_grid([a for a in filtered_apps if a["category"] == "ألعاب"])
  with tab_apps:
    render_apps_grid([a for a in filtered_apps if a["category"] == "تطبيقات"])
  with tab_tools:
    render_apps_grid([a for a in filtered_apps if a["category"] == "أدوات"])


