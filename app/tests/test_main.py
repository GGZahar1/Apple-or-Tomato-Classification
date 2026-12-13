from io import BytesIO
from fastapi.testclient import TestClient
from PIL import Image
from app.main import app


client = TestClient(app)


def create_test_image():
    image = Image.new("RGB", (224, 224), color="red")
    buffer = BytesIO()
    image.save(buffer, format="JPEG")
    buffer.seek(0)
    return buffer


def test_valid_image():
    image = create_test_image()

    response = client.post(
        "/predict",
        files={"file": ("apple.jpg", image, "image/jpeg")},
    )

    assert response.status_code == 200
    assert "Apple" in response.text or "Tomato" in response.text


def test_invalid_image():
    response = client.post(
        "/predict",
        files={"file": ("test.txt", b"not a image", "text/plain")},
    )

    assert response.status_code == 400


def test_large_file():
    large_file = b"x" * (10 * 1024 * 1024 + 1)
    response = client.post(
        "/predict",
        files={"file": ("large.jpg", large_file, "image/jpeg")},
    )

    assert response.status_code == 400
