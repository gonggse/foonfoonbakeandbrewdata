🚀 3. บอก poetry ให้สร้าง venv ใน project (เร็วกว่า)
poetry config virtualenvs.in-project true


แล้วลบ env เก่า:

poetry env remove python


แล้วติดตั้งใหม่:

poetry install

source .venv/bin/activate
