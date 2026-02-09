import numpy as np
import streamlit as st
import joblib
from PIL import Image, ImageOps

MODEL_PATH = "models/mnist_pipeline.joblib"


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


def preprocess_image(uploaded_file):
    '''
    Förbehandlar en uppladdad bild så att den matchar MNIST-formatet:
    - gråskala
    - invertering (vanligt att uppladdade bilder är svart siffra på vit bakgrund)
    - center-crop till kvadrat
    - resize till 28x28
    - flatten till (1, 784)
    '''
    img = Image.open(uploaded_file).convert("L")

    # Invertera för att likna MNIST-kontrast (vit siffra på svart bakgrund)
    img = ImageOps.invert(img)

    # Center-crop till kvadrat
    w, h = img.size
    m = min(w, h)
    left = (w - m) // 2
    top = (h - m) // 2
    img = img.crop((left, top, left + m, top + m))

    # Resize till 28x28
    img = img.resize((28, 28))

    arr = np.array(img).astype(np.float32)
    x = arr.reshape(1, -1)
    return img, x


def main():
    st.set_page_config(page_title="MNIST Predictor", layout="centered")
    st.title("MNIST – Prediktera handskrivna siffror")
    st.write("Ladda upp en bild på en handskriven siffra (helst centrerad).")

    try:
        model = load_model()
    except Exception as e:
        st.error("Kunde inte ladda modellen. Kör först notebooken så att modellen sparas i models/.")
        st.code(str(e))
        return

    uploaded = st.file_uploader("Ladda upp bild (png/jpg/jpeg)", type=["png", "jpg", "jpeg"])

    if uploaded is not None:
        preview, x = preprocess_image(uploaded)

        st.subheader("Förbehandlad bild (28×28)")
        st.image(preview, width=180)

        pred = model.predict(x)[0]

        st.subheader("Resultat")
        st.write(f"**Predikterad siffra:** {pred}")

        if hasattr(model, "predict_proba"):
            proba = model.predict_proba(x)[0]
            top_idx = np.argsort(proba)[::-1][:3]
            st.write("Topp-3 sannolikheter:")
            for i in top_idx:
                st.write(f"{i}: {proba[i]:.3f}")

        st.caption(
            "Ny data måste transformeras på samma sätt som träningsdatan. "
            "Här gör vi gråskala, invertering, resize 28×28 och flatten till 784 features."
        )


if __name__ == "__main__":
    main()
