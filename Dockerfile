FROM python:3.12-slim
WORKDIR /app
COPY non_web_app.py .
ENTRYPOINT ["python", "non_web_app.py"]
