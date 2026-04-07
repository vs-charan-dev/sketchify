import io

import cv2
import numpy as np
import streamlit as st
from PIL import Image


def convert_to_sketch(input_image: Image.Image, blur_intensity: int) -> Image.Image:
    # Ensure the Gaussian kernel is always odd for OpenCV.
    kernel_size = blur_intensity if blur_intensity % 2 == 1 else blur_intensity + 1

    image_rgb = input_image.convert("RGB")
    image_array = np.array(image_rgb)
    image_bgr = cv2.cvtColor(image_array, cv2.COLOR_RGB2BGR)

    grayscale = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)
    inverted = cv2.bitwise_not(grayscale)
    blurred = cv2.GaussianBlur(inverted, (kernel_size, kernel_size), 0)
    inverted_blur = cv2.bitwise_not(blurred)
    sketch = cv2.divide(grayscale, inverted_blur, scale=256.0)

    return Image.fromarray(sketch)


st.set_page_config(page_title="Sketchify", page_icon="✏️", layout="wide")

st.title("Sketchify - Image to Pencil Sketch")
st.write("Upload a photo and convert it into a pencil sketch in seconds.")

uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    source_image = Image.open(uploaded_file)

    with st.sidebar:
        sketch_detail_level = st.slider(
            "Sketch Detail Level",
            min_value=11,
            max_value=111,
            value=31,
            step=2,
            help="Higher values create a softer, smoother sketch.",
        )

    sketch_image = convert_to_sketch(source_image, sketch_detail_level)

    col_original, col_sketch = st.columns(2)

    with col_original:
        st.subheader("Original")
        st.image(source_image, use_container_width=True)

    with col_sketch:
        st.subheader("Sketch")
        st.image(sketch_image, use_container_width=True)

        download_buffer = io.BytesIO()
        sketch_image.save(download_buffer, format="PNG")
        st.download_button(
            label="Download Sketch",
            data=download_buffer.getvalue(),
            file_name="my_sketch.png",
            mime="image/png",
        )
else:
    st.info("Upload a JPG or PNG image to start.")
