FROM python:3.13-slim
RUN pip install --no-cache-dir openfeature-sdk==0.11.0 openfeature-provider-flagd==0.6.2
COPY app.py /app.py
USER 1000
CMD ["python", "-u", "/app.py"]
