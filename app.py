import streamlit as st
import torch
from PIL import Image
from transformers.models.blip import BlipProcessor, BlipForConditionalGeneration

st.set_page_config(page_title="Image Captioning", page_icon="🖼️", layout="centered")

MODEL_NAME = "Salesforce/blip-image-captioning-base"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"


@st.cache_resource
def load_model():
    processor = BlipProcessor.from_pretrained(MODEL_NAME)
    model = BlipForConditionalGeneration.from_pretrained(MODEL_NAME).to(DEVICE)
    model.eval()
    return processor, model


def generate_caption(image: Image.Image, max_new_tokens: int = 50) -> str:
    processor, model = load_model()
    inputs = processor(images=image, return_tensors="pt").to(DEVICE)

    with torch.no_grad():
        output_ids = model.generate(**inputs, max_new_tokens=max_new_tokens)

    return processor.decode(output_ids[0], skip_special_tokens=True).strip()


st.title("Image Captioning App")
st.write("Upload an image and generate a caption using the pre-trained BLIP model.")

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png", "webp"],
)

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption=uploaded_file.name, width="stretch")

    if st.button("Generate Caption", type="primary"):
        with st.spinner("Loading model and generating caption..."):
            caption = generate_caption(image)
        st.success(f"**Caption:** {caption}")