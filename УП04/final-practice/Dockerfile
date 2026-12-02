FROM python:3.12-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py store.py rag.py tools.py check_models.py ./
COPY knowledge/ knowledge/
COPY certs/russian_trusted_root_ca_pem.crt certs/
CMD ["python", "main.py"]
