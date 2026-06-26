"""data/products.xlsx, data/purchases.xlsx 더미 데이터 생성 스크립트."""
import random
from datetime import date, timedelta

import pandas as pd

random.seed(42)

BRANDS = [
    "폴리테루", "아더에러", "커버낫", "디스이즈네버댓", "마르디메크르디",
    "뉴발란스", "나이키", "아디다스",
]

CATEGORIES = ["아우터", "상의", "하의", "신발", "액세서리"]

CATEGORY_NAME_WORDS = {
    "아우터": ["오버사이즈 코트", "후드 집업", "퀄팅 재킷", "무스탕", "트렌치코트"],
    "상의": ["크루넥 스웨트셔츠", "오버핏 티셔츠", "체크 셔츠", "니트 베스트", "롱슬리브 티"],
    "하의": ["와이드 데님", "카고 팬츠", "트랙 팬츠", "코듀로이 슬랙스", "조거 팬츠"],
    "신발": ["청키 스니커즈", "러닝화", "캔버스 슈즈", "워커 부츠", "샌들"],
    "액세서리": ["버킷햇", "크로스백", "비니", "벨트", "양말 세트"],
}

CATEGORY_PRICE_RANGE = {
    "아우터": (120000, 380000),
    "상의": (39000, 99000),
    "하의": (49000, 129000),
    "신발": (69000, 189000),
    "액세서리": (15000, 59000),
}

CHANNELS = ["무신사", "29CM", "올리브영", "오프라인"]

N_PRODUCTS = 50
N_PURCHASES = 50


def make_products():
    rows = []
    for product_id in range(1, N_PRODUCTS + 1):
        category = random.choice(CATEGORIES)
        brand = random.choice(BRANDS)
        name_word = random.choice(CATEGORY_NAME_WORDS[category])
        product_name = f"{brand} {name_word}"
        low, high = CATEGORY_PRICE_RANGE[category]
        price = round(random.randint(low, high) / 1000) * 1000
        rows.append({
            "product_id": product_id,
            "상품명": product_name,
            "브랜드": brand,
            "카테고리": category,
            "정가": price,
        })
    return pd.DataFrame(rows)


def make_purchases(products_df):
    start_date = date(2025, 1, 1)
    end_date = date(2026, 6, 26)
    date_span = (end_date - start_date).days

    rows = []
    for purchase_id in range(1, N_PURCHASES + 1):
        product = products_df.sample(1).iloc[0]
        purchase_date = start_date + timedelta(days=random.randint(0, date_span))
        discount_rate = random.uniform(0.5, 1.0)
        purchase_price = int(round(product["정가"] * discount_rate / 100) * 100)
        is_returned = random.random() < 0.12
        rows.append({
            "purchase_id": purchase_id,
            "product_id": int(product["product_id"]),
            "구매날짜": purchase_date,
            "구매가격": purchase_price,
            "구매채널": random.choice(CHANNELS),
            "반품여부": "Y" if is_returned else "N",
        })
    return pd.DataFrame(rows)


def main():
    products_df = make_products()
    purchases_df = make_purchases(products_df)

    products_df.to_excel("data/products.xlsx", index=False)
    purchases_df.to_excel("data/purchases.xlsx", index=False)
    print("Saved data/products.xlsx and data/purchases.xlsx")


if __name__ == "__main__":
    main()
