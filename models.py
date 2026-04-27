import os
import sys

# Автоматическая попытка исправить проблему с библиотекой
try:
    from peewee import *
except ImportError:
    import subprocess
    print("Библиотека peewee не найдена. Пытаюсь установить...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "peewee"])
    from peewee import *

# 1. Настройка базы данных (создаст файл в той же папке, где лежит скрипт)
db_path = os.path.join(os.path.dirname(__file__), 'specialties.db')
db = SqliteDatabase(db_path)

# 2. Описание моделей (3НФ)
class BaseModel(Model):
    class Meta:
        database = db

class Specialty(BaseModel):
    """Справочник специальностей"""
    code = CharField(unique=True, max_length=15, verbose_name="Код")
    name = CharField(max_length=255, verbose_name="Название")
    # Поля не могут быть NULL согласно требованию на оценку 3

class FGOS(BaseModel):
    """Справочник ФГОС"""
    fgos_version = CharField(unique=True, max_length=100, verbose_name="Версия ФГОС")

class SpecialtyFGOS(BaseModel):
    """Транзитивная таблица (Многие-ко-многим)"""
    specialty = ForeignKeyField(Specialty, backref='fgos_links')
    fgos = ForeignKeyField(FGOS, backref='specialty_links')

# 3. Функция инициализации
def init_db():
    try:
        db.connect()
        db.create_tables([Specialty, FGOS, SpecialtyFGOS], safe=True)
        print("---")
        print(f"УСПЕХ: База данных создана по пути: {db_path}")
        print("Таблицы Specialty, FGOS, SpecialtyFGOS готовы.")
        print("---")
    except Exception as e:
        print(f"Ошибка при создании БД: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    init_db()
