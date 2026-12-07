FROM python:3.13-slim 

WORKDIR /ml_model_training 

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1 

COPY pyproject.toml uv.lock ./ 

RUN uv sync --frozen --no-install-project --no-develop 

COPY . .

