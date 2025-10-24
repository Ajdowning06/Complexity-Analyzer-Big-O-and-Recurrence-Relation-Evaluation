FROM python:3.10-slim
WORKDIR /usr/src/app
RUN pip install flask
COPY app.py .
EXPOSE 5002
CMD ["python", "app.py"]