import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="패션 쇼핑 기록 대시보드", page_icon="🛍️", layout="wide")


@st.cache_data
def load_data():
    products = pd.read_excel("data/products.xlsx")
    purchases = pd.read_excel("data/purchases.xlsx")
    df = purchases.merge(products, on="product_id", how="left")
    df["구매날짜"] = pd.to_datetime(df["구매날짜"])
    df["구매월"] = df["구매날짜"].dt.to_period("M").astype(str)
    return df


df = load_data()

st.title("🛍️ 패션 쇼핑 기록 대시보드")

# 상단 지표
total_spent = int(df["구매가격"].sum())
purchase_count = len(df)
avg_price = int(df["구매가격"].mean())

col1, col2, col3 = st.columns(3)
col1.metric("총 지출액", f"{total_spent:,}원")
col2.metric("구매 건수", f"{purchase_count}건")
col3.metric("평균 구매가격", f"{avg_price:,}원")

st.divider()

# 월별 지출 추이
monthly_spend = df.groupby("구매월", as_index=False)["구매가격"].sum().sort_values("구매월")
fig_monthly = px.line(
    monthly_spend, x="구매월", y="구매가격", markers=True, title="월별 지출 추이"
)
st.plotly_chart(fig_monthly, use_container_width=True)

col4, col5 = st.columns(2)

with col4:
    brand_spend = (
        df.groupby("브랜드", as_index=False)["구매가격"]
        .sum()
        .sort_values("구매가격", ascending=False)
    )
    fig_brand = px.bar(
        brand_spend, x="브랜드", y="구매가격", title="브랜드별 지출"
    )
    st.plotly_chart(fig_brand, use_container_width=True)

with col5:
    category_spend = df.groupby("카테고리", as_index=False)["구매가격"].sum()
    fig_category = px.pie(
        category_spend, names="카테고리", values="구매가격", title="카테고리별 지출 비중"
    )
    st.plotly_chart(fig_category, use_container_width=True)

channel_count = df.groupby("구매채널", as_index=False).size().rename(columns={"size": "구매건수"})
fig_channel = px.bar(
    channel_count, x="구매채널", y="구매건수", title="구매채널별 구매 건수"
)
st.plotly_chart(fig_channel, use_container_width=True)

st.divider()

st.subheader("전체 구매 내역")
display_df = df[
    [
        "purchase_id",
        "구매날짜",
        "상품명",
        "브랜드",
        "카테고리",
        "구매가격",
        "구매채널",
        "반품여부",
    ]
].sort_values("구매날짜", ascending=False)
st.dataframe(display_df, use_container_width=True, hide_index=True)
