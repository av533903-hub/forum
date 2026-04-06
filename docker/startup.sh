#!/bin/bash
set -e

echo "========================================"
echo "Starting startup script at $(date)"
echo "========================================"

echo "Waiting for database to be ready..."
until PGPASSWORD=$DB_PASSWORD psql -h "$DB_HOST" -U "$DB_USER" -d "$DB_NAME" -c '\q' 2>/dev/null; do
  echo "Postgres is unavailable - sleeping"
  sleep 1
done

echo "Database is ready!"

# Check if migrations exist, create them if not (for development)
echo "Checking for missing migrations..."
python manage.py makemigrations --dry-run | grep "No changes detected" || python manage.py makemigrations

echo "Running migrations..."
python manage.py migrate

echo "Collecting static files..."
python manage.py collectstatic --noinput

echo "Starting application..."
exec "$@"