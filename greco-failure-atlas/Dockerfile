FROM python:3.12-slim

WORKDIR /app
COPY atlas.py /app/atlas.py
COPY data /app/data
COPY examples /app/examples
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

CMD ["python", "/app/atlas.py", "--all", "--gbv", "/app/examples/ra1990_style.gbv", "--out", "/app/output/atlas_report.json"]
