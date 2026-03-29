# 1. Start from an official Python base image
FROM python:3.11-slim

# 2. Set environment variables
#    - Prevents Python from writing .pyc files
#    - Ensures print/logs show up immediately in Docker logs
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Set the working directory inside the container
WORKDIR /test

# 4. Install dependencies first (this layer gets cached by Docker)
COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

# 5. Copy the rest of your project into the container
COPY . .

# 6. Collect static files (for production)
RUN python manage.py collectstatic --noinput

# 7. Expose the port the app will run on
EXPOSE 8000

# 8. Run the app using Django's built-in server
#    (For production, swap this with gunicorn)
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]