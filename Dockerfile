FROM python:3.14.3
WORKDIR /task
COPY . .
CMD ["python", "logger.py"]
