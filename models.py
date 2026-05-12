import os
import sys

try:
    from peewee import *
except ImportError:
    import subprocess
    print("Библиотека peewee не найдена. Пытаюсь установить...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "peewee"])
    from peewee import *

# 1. Настройка базы данных
db_path = os.path.join(os.path.dirname(__file__), 'specialties.db')
db = SqliteDatabase(db_path)

# 2. Описание моделей (3НФ)
class BaseModel(Model):
    class Meta:
        database = db

class Specialty(BaseModel):
    """Справочник специальностей"""
    
    code = CharField(unique=True, max_length=12, verbose_name="Код", null=False)
    name = CharField(max_length=255, verbose_name="Название", null=False)

class FGOS(BaseModel):
    """Справочник ФГОС"""
    
    fgos_version = CharField(max_length=100, verbose_name="Версия ФГОС", null=False)

class SpecialtyFGOS(BaseModel):
    """Транзитивная таблица (Многие-ко-многим)"""
    specialty = ForeignKeyField(Specialty, backref='fgos_links', on_delete='CASCADE')
    fgos = ForeignKeyField(FGOS, backref='specialty_links', on_delete='CASCADE')

    class Meta:
        indexes = (
            (('specialty', 'fgos'), True),
        )

# 3. Функция инициализации
def init_db():
    try:
        db.connect()
        db.create_tables([Specialty, FGOS, SpecialtyFGOS], safe=True)
        print("---")
        print(f"УСПЕХ: База данных создана согласно документации (Вариант 6).")
        print(f"Путь: {db_path}")
        print("Проверка: Код специальности max 12 симв., уникальность связей включена.")
        print("---")
    except Exception as e:
        print(f"Ошибка при создании БД: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    init_db()
