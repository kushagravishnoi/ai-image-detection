# AI Image Detection

A Flask API prototype for exploring how an image-authenticity classifier could be served. It includes an image-upload API and a separate TensorFlow/Keras CNN architecture.

> **Project status: API prototype.** The upload endpoint returns a fixed demo result. No trained weights or evaluation dataset are included, and the CNN is not connected to the API. The API output is not evidence that an image is real or AI-generated.

## Quick start

Run these commands from a terminal. The API demo does not require TensorFlow, a GPU, or a database.

```bash
git clone https://github.com/kushagravishnoi/ai-image-detection.git
cd ai-image-detection
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r backend/requirements-api.txt
python -m flask --app backend.app:create_app run --host 127.0.0.1
```

On Windows PowerShell, use `py -m venv .venv` and `.\.venv\Scripts\Activate.ps1` in place of the virtual environment commands. The other commands stay the same.

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) to see the API overview, or try the following from another terminal:

```bash
curl --fail http://127.0.0.1:5000/health

# Replace sample.png with the path to an image you own.
curl --fail -F 'file=@sample.png' http://127.0.0.1:5000/api/detect
```

The upload response includes the sanitized filename and an analysis ID. The `classification` and `confidence` fields are hard-coded; uploading another image does not change those values. Requests without a file or with an unsupported extension return HTTP 400. The API checks the file extension, not whether the uploaded bytes decode as an image.

## API at a glance

| Endpoint | What it does today |
| --- | --- |
| `GET /` | API overview |
| `GET /health` | Flask liveness check, not model readiness |
| `POST /api/detect` | Accepts a multipart `file` and returns a demo response |
| `GET /api/status`, `GET /api/models`, `GET /api/metrics` | Example status, model catalog, and metrics; not measured results |
| `GET /api/results/<analysis_id>` | Example response; does not retrieve stored results |
| `POST /api/models/train`, `POST /api/batch`, `GET /api/batch/<batch_id>` | Prototype responses; no background jobs are run |

## How the repo is organized

| Path | Purpose |
| --- | --- |
| [`backend/app.py`](backend/app.py) | Flask application factory and health route |
| [`backend/routes.py`](backend/routes.py) | Upload validation and demo API responses |
| [`models/cnn_detector.py`](models/cnn_detector.py) | CNN architecture with 224 × 224 RGB input and a single sigmoid output |
| [`tests/`](tests/) | API smoke tests that run without model weights |

## Run the tests

With the same virtual environment active, run:

```bash
python -m unittest discover -s tests -v
```

The tests cover API liveness, the multipart upload response, and input rejection. They do not assess classifier accuracy.

## Next milestone

Connect trained CNN weights to the upload endpoint, then report measured results on a held-out dataset. Until then, keep the API local and don't use its output to make authenticity decisions.

## License

[MIT](LICENSE).
