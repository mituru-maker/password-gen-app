import streamlit as st
import random
import string

st.set_page_config(page_title="パスワード生成器", page_icon="🔐")

st.title("🔐 安全なパスワード生成器")
st.write("ボタンを押すだけで、解読されにくいパスワードを作成します。")

# 設定：パスワードの長さ
length = st.slider("パスワードの長さを選んでください", min_value=8, max_value=32, value=12)

# 設定：使う文字の種類
use_digits = st.checkbox("数字を入れる (0-9)", value=True)
use_symbols = st.checkbox("記号を入れる (!@#$など)", value=True)

if st.button("パスワードを生成する"):
    # 使える文字のセットを作る
    characters = string.ascii_letters # 最初は英字(大文字・小文字)のみ
    if use_digits:
        characters += string.digits # 数字を足す
    if use_symbols:
        characters += string.punctuation # 記号を足す
    
    # ランダムに選んでパスワードを作る
    password = "".join(random.choice(characters) for _ in range(length))
    
    # 結果を表示
    st.divider()
    st.subheader("生成されたパスワード:")
    st.code(password) # コピーしやすい専用枠で表示
    st.success("このパスワードは安全です！")