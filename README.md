
# Apple or Tomato Classification

A local web application that uses a Convolutional Neural Network (CNN) to classify images of apples and tomatoes.

## Technologies

- Python
- FastAPI
- TensorFlow / Keras
- NumPy
- Pillow
- HTML / CSS / JavaScript

## Dataset

[Kaggle Dataset](https://www.kaggle.com/datasets/samuelcortinhas/apples-or-tomatoes-image-classification)

## Google Colab

[Google Colab Notebook](https://colab.research.google.com/drive/138rk9yrQ71VBo86z36kf0BNhQUxdQEWN)

## Model

- Architecture: CNN
- Input image size: 224x224
- Classes: Apples and Tomatoes
- Test accuracy: 84.54%

## Installation

Clone the repository:

```bash
git clone https://github.com/GGZahar1/Apple-or-Tomato-Classification.git
cd Apple-or-Tomato-Classification
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

Start the server:

```bash
uvicorn app.main:app --reload
```

Open the application in your browser:

http://127.0.0.1:8000

## Examples

![Classification Result](<docs/images/Знімок екрана 2026-12-11 235720.png>)

## Supported Image Formats

- JPG
- JPEG
- PNG
- WEBP
