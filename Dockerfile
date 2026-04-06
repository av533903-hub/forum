FROM python:3.10-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV DJANGO_SETTINGS_MODULE=forum.settings

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    patch \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Apply custom patches to installed packages
COPY docker/patches /patches
RUN cd /usr/local/lib/python3.10/site-packages && \
    patch -p1 < /patches/ckeditor_uploader_urls.patch

# Copy project
COPY . .

# Collect static files
RUN python manage.py collectstatic --noinput

RUN mkdir -p /app/media && \
    cp placeholder.jpg /app/media/placeholder.jpg 2>/dev/null || true

# Run startup script then gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "forum.wsgi:application"]