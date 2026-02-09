# Kunskapskontroll 2 – MNIST (ML)

Det här repot innehåller:
1) Teoretiska frågor 
2) Träning och utvärdering av minst två ML-modeller på MNIST (01_mnist_training.ipynb)
3) Streamlit-app för att prediktera ny data genom bilduppladdning (app.py)

## Struktur
- **01_mnist_training.ipynb**: tränar modeller, väljer bästa via validering, utvärderar på testdata och sparar modellen.
- **models/mnist_pipeline.joblib**: sparad modell (skapas av notebooken).
- **app.py**: Streamlit-app som laddar modellen och predikterar uppladdad bild.
- **teoretiska_frågor.md**: teoretiska svar.
- **självutvärdering.md**: självutvärdering.

## Installation
```bash
pip install -r requirements.txt
```

## Träna modellen
Öppna och kör notebooken:
- `01_mnist_training.ipynb`

Efter körning skapas:
- `models/mnist_pipeline.joblib`

## Starta Streamlit
```bash
streamlit run app.py
```

## Kommentar om “ny data”
För att kunna prediktera måste bilden göras kompatibel med MNIST:
- gråskala
- invertering (för att matcha MNIST-liknande kontrast)
- center-crop (kvadrat)
- resize till 28×28
- flatten till 784 features
