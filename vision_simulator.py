import streamlit as st
import numpy as np
from PIL import Image, ImageFilter, ImageOps
from io import BytesIO


def simulate_vision(image, mode, blur_level):

    image = image.convert("RGB")

    matrices = {
        "Protanopia": [
            [0.567, 0.433, 0],
            [0.558, 0.442, 0],
            [0, 0.242, 0.758]
        ],
        "Deuteranopia": [
            [0.625, 0.375, 0],
            [0.700, 0.300, 0],
            [0, 0.300, 0.700]
        ],
        "Tritanopia": [
            [0.950, 0.050, 0],
            [0, 0.433, 0.567],
            [0, 0.475, 0.525]
        ]
    }

    if mode == "Normal Vision":
        return image

    if mode == "Achromatopsia":
        return ImageOps.grayscale(image).convert("RGB")

    if mode == "Blurred Vision":
        return image.filter(
            ImageFilter.GaussianBlur(blur_level)
        )

    if mode in matrices:
        pixels = np.asarray(image, dtype=np.float32)
        matrix = np.array(matrices[mode])
        result = pixels @ matrix.T
        result = np.clip(result, 0, 255).astype(np.uint8)
        return Image.fromarray(result)

    return image


def show_vision_simulator():

    st.title("Vision Accessibility Simulator")

    st.markdown(
        "Understand visual accessibility barriers "
        "through interactive website simulations."
    )

    st.info(
        "Upload a website screenshot to explore "
        "different visual accessibility conditions."
    )

    uploaded_file = st.file_uploader(
        "Upload website screenshot",
        type=["png", "jpg", "jpeg", "webp"]
    )

    descriptions = {
        "Normal Vision":
            "Displays the original image.",
        "Protanopia":
            "Simulates reduced perception of red colours.",
        "Deuteranopia":
            "Simulates reduced perception of green colours.",
        "Tritanopia":
            "Simulates difficulty distinguishing "
            "blue and yellow colours.",
        "Achromatopsia":
            "Displays a grayscale approximation.",
        "Blurred Vision":
            "Approximates reduced visual sharpness."
    }

    mode = st.selectbox(
        "Select vision condition",
        list(descriptions.keys())
    )

    st.caption(descriptions[mode])

    blur_level = 4

    if mode == "Blurred Vision":
        blur_level = st.slider(
            "Blur intensity",
            min_value=1,
            max_value=15,
            value=4
        )

    if uploaded_file is not None:

        try:
            original = Image.open(uploaded_file)
            original.thumbnail((2000, 2000))
            original = original.convert("RGB")

            simulated = simulate_vision(
                original, mode, blur_level
            )

            st.subheader("Visual Comparison")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("### Original Website")
                st.image(
                    original,
                    use_container_width=True
                )

            with col2:
                st.markdown(f"### {mode}")
                st.image(
                    simulated,
                    use_container_width=True
                )

            buffer = BytesIO()
            simulated.save(buffer, format="PNG")

            st.download_button(
                label="Download Simulated Image",
                data=buffer.getvalue(),
                file_name="accessable_simulation.png",
                mime="image/png"
            )

        except Exception:
            st.error(
                "Unable to open this image. "
                "Please upload a valid screenshot."
            )

    st.divider()

    st.subheader("Accessibility Recommendations")

    st.markdown("""
- Maintain sufficient colour contrast.
- Avoid communicating information through colour alone.
- Use clear labels and readable fonts.
- Provide text alternatives for meaningful images.
- Support browser zoom and text resizing.
- Use visible keyboard focus indicators.
    """)

    st.caption(
        "These simulations are simplified approximations. "
        "They do not reproduce every person's visual "
        "experience or establish WCAG compliance."
    )