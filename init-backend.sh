#!/bin/bash

apps=(accounts rooms bookings services payments reviews)

touch backend/apps/__init__.py

for a in "${apps[@]}"; do
  d="backend/apps/$a"
  mkdir -p "$d/migrations"
  touch "$d/__init__.py" "$d/apps.py" "$d/models.py" "$d/serializers.py" "$d/views.py" "$d/urls.py" "$d/admin.py" "$d/migrations/__init__.py"
done

d="backend/apps/reports"
mkdir -p "$d"
touch "$d/__init__.py" "$d/apps.py" "$d/views.py" "$d/urls.py"

echo "Đã tạo xong khung backend."