import streamlit as st
import requests

st.title("📮 郵便番号検索")

zipcode = st.text_input("郵便番号を入力（例: 1000001）")

if st.button("検索"):
    url = f"https://zipcloud.ibsnet.co.jp/api/search?zipcode={zipcode}"
    response = requests.get(url)
    data = response.json()

    if data["results"]:
        result = data["results"][0]
        st.write(f"## {result['address1']}{result['address2']}{result['address3']}")
    else:
        st.error("該当する住所が見つかりませんでした")
