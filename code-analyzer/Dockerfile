FROM python:3.10-slim
WORKDIR /usr/src/app
RUN pip install flask requests
COPY app.py .
EXPOSE 5000
CMD ["python", "app.py"]