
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

[Apples or Tomatoes Image Classification Dataset](https://www.kaggle.com/datasets/samuelcortinhas/apples-or-tomatoes-image-classification)

## Google Colab

[Google Colab Notebook](https://colab.research.google.com/drive/138rk9yrQ71VBo86z36kf0BNhQUxdQEWN)

## Model

- Architecture: CNN (Keras Sequential)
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

**Windows:**
```bash
python -m venv .venv
```

**Linux / macOS:**
```bash
python3 -m venv .venv
```

Activate the virtual environment:

**Windows (CMD):**
```bash
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Open the application in your browser:

http://127.0.0.1:8000


## Run the Tests
```bash
python -m pytest app/tests/ -v
```

## Examples

![Classification Result](docs/images/classification-result.png)

## Supported Image Formats

- JPG
- JPEG
- PNG
- WEBP
