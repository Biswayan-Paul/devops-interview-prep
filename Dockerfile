# syntax=docker/dockerfile:1

# ---- Stage 1: install dependencies ----------------------------------------
FROM python:3.13-slim AS deps
WORKDIR /build
COPY app/requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# ---- Stage 2: small runtime image -------------------------------------------
FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Run as a non-root user (UID 10001 matches runAsUser in k8s/deployment.yaml)
RUN useradd --create-home --uid 10001 appuser
WORKDIR /srv

COPY --from=deps /install /usr/local
COPY app/ ./app/

# The pipeline passes the Git commit SHA here, so GET / shows which build is live
ARG APP_VERSION=dev
ENV APP_VERSION=${APP_VERSION}

USER 10001
EXPOSE 8080
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "2", "app.main:app"]
