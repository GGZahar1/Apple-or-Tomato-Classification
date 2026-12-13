from io import BytesIO
from fastapi import FastAPI, Request, UploadFile, File
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import tensorflow as tf
import numpy as np
from PIL import Image, UnidentifiedImageError


model = tf.keras.models.load_model("app/model/classifier.keras")


app = FastAPI()

TEMPLATES = Jinja2Templates(directory="app/templates")
MAX_FILE_SIZE = 10 * 1024 * 1024
app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.get("/")
async def get_homepage(request: Request):
    return TEMPLATES.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.post("/predict")
def predict(
        request: Request,
        file: UploadFile = File(...)
):
    contents = file.file.read(MAX_FILE_SIZE + 1)

    if len(contents) > MAX_FILE_SIZE:
        return TEMPLATES.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "error": "File size must not exceed 10 MB."
            },
            status_code=400
        )

    try:
        image = Image.open(BytesIO(contents))
        if image.format not in ["JPEG", "PNG", "WEBP"]:
            return TEMPLATES.TemplateResponse(
                request=request,
                name="index.html",
                context={
                    "error": "Only JPG, JPEG,"
                             " PNG and WEBP images are supported."
                },
                status_code=400
            )

        image = image.convert("RGB")
        image = image.resize((224, 224))

        image_array = np.array(image)
        image_array = np.expand_dims(image_array, axis=0)

        prediction = model.predict(image_array, verbose=0)[0][0]
        if prediction < 0.5:
            result = "Apple"
            confidence = (1 - prediction) * 100
        else:
            result = "Tomato"
            confidence = prediction * 100
        return TEMPLATES.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "result": result,
                "confidence": round(float(confidence), 2)
            }
        )
    except (
        UnidentifiedImageError,
        OSError,
        Image.DecompressionBombError
    ):
        return TEMPLATES.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "error": "Invalid or corrupted image."
            },
            status_code=400
        )
