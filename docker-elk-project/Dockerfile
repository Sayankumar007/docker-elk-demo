# lightweight image version
FROM python:3.9-slim   

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# assume we are using two apps simultaneously.
CMD ["sh", "-c", "python flask_app.py & python system_app.py && wait"]      

# Ensures container stays alive properly
# Cleaner process handling
