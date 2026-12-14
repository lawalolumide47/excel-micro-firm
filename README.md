# Excel Micro Firm Limited — Website

## Quick start

```bash
# 1. Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate          # macOS/Linux
# .venv\Scripts\activate           # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Copy environment template
cp .env.example .env

# 4. Create database tables
python manage.py makemigrations core
python manage.py migrate

# 5. Seed default services and settings
python manage.py seed_data

# 6. Create admin account
python manage.py createsuperuser

# 7. Run
python manage.py runserver