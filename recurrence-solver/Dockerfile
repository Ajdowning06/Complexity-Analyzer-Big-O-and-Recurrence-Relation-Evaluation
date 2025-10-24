FROM python:3.10-slim
WORKDIR /usr/src/app
# SymPy is included to allow symbolic math capabilities later
RUN pip install flask requests sympy
COPY app.py .
EXPOSE 5001
CMD ["python", "app.py"]