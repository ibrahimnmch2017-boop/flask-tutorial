FROM python:3.14-slim
WORKDIR /docker-tutorial
RUN useradd --uid 10001 worker
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . /docker-tutorial
USER worker
STOPSIGNAL SIGINT
CMD ["flask", "--app", "hello", "run","--host", "0.0.0.0"]
