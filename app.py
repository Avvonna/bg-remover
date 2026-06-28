import io

import streamlit as st
from PIL import Image, ImageOps

from remover import BackgroundRemover

st.set_page_config(page_title="Удаление фона", page_icon="✂️")


@st.cache_resource
def load_model():
    return BackgroundRemover()


st.title("Удаление фона")

uploaded = st.file_uploader(
    "Фото", type=["jpg", "jpeg", "png", "webp"], label_visibility="collapsed"
)

if uploaded is not None:
    image = ImageOps.exif_transpose(Image.open(uploaded))

    left, right = st.columns(2)
    with left:
        st.subheader("Оригинал")
        st.image(image, width='stretch')

    if st.button("Удалить фон", type="primary"):
        with st.spinner("Обрабатываю…"):
            result = load_model().remove(image)

        with right:
            st.subheader("Результат")
            st.image(result, width='stretch')

        buf = io.BytesIO()
        result.save(buf, format="PNG")
        st.download_button("Скачать PNG", buf.getvalue(), "result.png", "image/png")
