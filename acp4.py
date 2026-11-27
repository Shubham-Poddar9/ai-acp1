
import io
import requests
import streamlit as st
from huggingface_hub import InferenceClient

st.set_page_config(page_title="AI Image Generator", page_icon="🎨")

st.title("🎨 Safe AI Image Generator")
st.write("Generate images safely using AI.")

HF_API_KEY = st.secrets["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"]

client = InferenceClient(
    provider="auto",
    api_key=HF_API_KEY
)

MODELS = {
    "SDXL Lightning": "ByteDance/SDXL-Lightning",
    "SDXL Base": "stabilityai/stable-diffusion-xl-base-1.0",
    "SDXL Turbo": "stabilityai/sdxl-turbo",
    "Stable Diffusion 1.5": "runwayml/stable-diffusion-v1-5"
}

def check_prompt(prompt):
    try:
        response = requests.post(
            "https://filters-zeta.vercel.app/api/filter",
            json={"prompt": prompt},
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        return data.get("ok", False), data.get("reason", "")
    except Exception:
        return False, "Safety check unavailable."

model_name = st.selectbox("Choose Model", list(MODELS.keys()))
prompt = st.text_area("Enter Image Description")

if st.button("🎨 Generate Image", use_container_width=True):

    if not prompt.strip():
        st.warning("Please enter a prompt.")

    elif len(prompt) > 1000:
        st.warning("Prompt must be under 1000 characters.")

    else:
        with st.spinner("Checking prompt safety..."):
            safe, reason = check_prompt(prompt.strip())

        if not safe:
            st.error(reason or "Prompt blocked by safety filter.")

        else:
            try:
                with st.spinner("Generating image..."):
                    image = client.text_to_image(
                        prompt=prompt.strip(),
                        model=MODELS[model_name]
                    )

                st.success("Image generated successfully!")
                st.image(image, use_container_width=True)

                buffer = io.BytesIO()
                image.save(buffer, format="PNG")

                st.download_button(
                    "📥 Download Image",
                    buffer.getvalue(),
                    "generated_image.png",
                    "image/png"
                )

            except Exception as e:
                st.error(f"Generation failed: {e}")

st.caption("Powered by Streamlit and Hugging Face 🛡️")
