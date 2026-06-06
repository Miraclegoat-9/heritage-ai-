import streamlit as st
import google.generativeai as genai
from PIL import Image

# ========== 基本設定 ==========
st.set_page_config(
    page_title="古蹟AI評分系統",
    page_icon="🏛️"
)

st.title("🏛️ 古蹟AI評分系統")

# 🔐 安全做法：從 Streamlit Secrets 讀 API KEY
api_key = st.secrets["GEMINI_API_KEY"]
genai.configure(api_key=api_key)

# ========== 防呆 ==========
if not api_key:
    st.error("❌ API Key 未設定，請聯絡管理員")
    st.stop()

# ========== 古蹟列表 ==========
sites = [
    "埃及金字塔",
    "羅馬競技場",
    "安平古堡",
    "舊台中車站",
    "淺草寺",
    "九份老街",
    "科隆主教座堂",
    "雅典衛城",
    "馬丘比丘",
    "大稻埕",
    "霧峰林家宅邸",
    "台中演武場",
    "摘星山莊"
]

site = st.selectbox("📍 請選擇古蹟", sites)

# ========== 上傳圖片 ==========
file = st.file_uploader("📷 拍照或上傳作品", type=["jpg", "jpeg", "png"])

if file:

    image = Image.open(file)
    st.image(image, caption="學生作品", use_container_width=True)

    # ========== 評分按鈕 ==========
    if st.button("🤖 開始AI評分"):

        with st.spinner("🧠 AI分析中，請稍候..."):

            model = genai.GenerativeModel("gemini-2.5-flash")

            prompt = f"""
你是一位「古蹟教育活動評審AI」。

學生抽到的古蹟：
{site}

請分析這張圖片是否符合該古蹟特徵。

評分規則：
- 不要因為畫工好壞扣分
- 重點是是否呈現古蹟特色
- 判斷結構與主要元素是否合理

評分面向：
1. 特徵完整度
2. 辨識度
3. 結構相似度
4. 細節表現

請用以下格式輸出：

🏛️ 古蹟：
(名稱)

⭐ 分數：
X/10

🔍 判斷依據：
...

📝 評語：
（簡短、適合學生）
"""

            response = model.generate_content([prompt, image])

        st.success("✅ 評分完成")
        st.markdown(response.text)
