FROM python:3-alpine

WORKDIR /app

# Prevent Python from writing pyc files to disk
ENV PYTHONDONTWRITEBYTECODE=1
# Prevent Python from buffering stdout and stderr
ENV PYTHONUNBUFFERED=1

COPY src/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY LICENSE README.md ./

COPY src/ ./src/

ENV PYTHONPATH=/app/src

ENTRYPOINT ["python", "-m", "gettext_validation.cli"]
