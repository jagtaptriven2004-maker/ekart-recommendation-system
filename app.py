import streamlit as st
import pandas as pd
from recommendation import RecommendationSystem

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------
st.set_page_config(
    page_title="E-Kart AI",
    page_icon="🛒",
    layout="wide"
)

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------
df = pd.read_csv("products.csv")
engine = RecommendationSystem("products.csv")
# REMOVE UNWANTED PRODUCTS

remove_products = [
    "Air Fryer",
    "Office Laptop",
    "Gaming Mouse Pad",
    "Room Heater",
    "Extension Board",
    "Graphic Tablet"
]

df = df[~df['name'].isin(remove_products)]

# ---------------------------------------------------
# CSS (FIXED FOR UNIFORM BLOCK SIZES)
# ---------------------------------------------------
st.markdown("""
<style>
    body { background:#f5f5f5; }
    .block-container { padding-top:2rem; padding-left:3rem; padding-right:3rem; }
    
    /* HERO & RECOMMEND BOX */
    .hero-box, .recommend-box {
        background: linear-gradient(135deg,#041227,#081a38);
        border-radius: 32px;
        padding: 60px;
        margin-bottom: 30px;
    }
    .hero-title { font-size: 68px; font-weight: 800; color: white; line-height: 1.1; }
    .orange { color: #ff5a1f; }
    .hero-sub, .recommend-sub { color: #d6d6d6; font-size: 20px; margin-top: 20px; }

    /* SECTION TITLE */
    .section-title {
        font-size: 42px;
        font-weight: 800;
        color: #111;
        margin: 40px 0 25px 0;
    }

    /* THE PRODUCT BLOCK FIX */
    .product-card {
        background: white;
        border-radius: 15px;
        padding: 15px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.05);
        height: 520px; /* Forces all blocks to be exact same height */
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        margin-bottom: 20px;
    }

    /* IMAGE UNIFORMITY FIX */
    .img-container {
        width: 100%;
        height: 200px; /* Fixed height for every image */
        overflow: hidden;
        border-radius: 10px;
    }
    
    .img-container img {
        width: 100%;
        height: 100%;
        object-fit: cover; /* This crops images to fit without stretching */
    }

    .footer { text-align: center; padding: 50px; color: #777; }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# HERO SECTION
# ---------------------------------------------------
col1, col2 = st.columns([1.4, 1])
with col1:
    st.markdown('<div class="hero-box"><div class="hero-title">Smart <span class="orange">AI Shopping</span><br>Recommendation System</div></div>', unsafe_allow_html=True)
with col2:
    st.image("https://images.unsplash.com/photo-1519389950473-47ba0277781c?q=80&w=1200&auto=format&fit=crop", use_container_width=True)

# ---------------------------------------------------
# SEARCH SECTION
# ---------------------------------------------------
st.markdown('<div class="recommend-box"><div class="hero-title" style="font-size:40px;">🤖 Smart Recommendation</div></div>', unsafe_allow_html=True)
query = st.text_input("", placeholder="Search products...")

# ---------------------------------------------------
# RECOMMENDATION LOGIC
# ---------------------------------------------------
if st.button("Get Smart Recommendations"):
    if query:
        recommendations = engine.recommend(query)
        st.markdown('<div class="section-title">🔥 Related Products</div>', unsafe_allow_html=True)
        r_cols = st.columns(3)
        for i, product in enumerate(recommendations[:3]):
            with r_cols[i]:
                st.markdown(f"""
                <div class="product-card">
                    <div class="img-container"><img src="{product['img']}" referrerpolicy="no-referrer"></div>
                    <div>
                        <h3>{product['name']}</h3>
                        <p style="color:gray;">{product['category']}</p>
                        <p>⭐ {product['rating']}</p>
                        <h2 style="color:#ff5a1f;">₹{product['price']}</h2>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                st.button("Add To Cart", key=f"rec_{i}")

# ---------------------------------------------------
# TRENDING PRODUCTS (UNIFORM LAYOUT)
# ---------------------------------------------------
st.markdown('<div class="section-title">🔥 Trending Products</div>', unsafe_allow_html=True)

t_cols = st.columns(4)
for i, (idx, product) in enumerate(df.iterrows()):
    with t_cols[i % 4]:
        # Using a container with a custom class to force uniform height and image cropping
        st.markdown(f"""
        <div class="product-card">
            <div class="img-container">
                <img src="{product['img']}" referrerpolicy="no-referrer">
            </div>
            <div class="product-info">
                <h4 style="margin-bottom:0;">{product['name']}</h4>
                <p style="color:gray; font-size:12px;">{product['category']}</p>
                <p style="margin:5px 0;">⭐ {product['rating']}</p>
                <h3 style="color:black;">₹{product['price']}</h3>
            </div>
        </div>
        """, unsafe_allow_html=True)
        st.button("Add To Cart", key=f"trend_{i}")

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------
st.markdown('<div class="footer"><h3>E-Kart AI</h3></div>', unsafe_allow_html=True)