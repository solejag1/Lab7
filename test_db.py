import unittest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, User


class TestDatabase(unittest.TestCase):

    def setUp(self):
        """
        Этот метод запускается ПЕРЕД каждым тестом.
        Здесь мы создаем чистую БД в памяти.
        """
        # :memory: означает, что БД живет только в ОЗУ
        self.engine = create_engine('sqlite:///:memory:')

        # Создаем таблицы
        Base.metadata.create_all(self.engine)

        # Создаем сессию
        Session = sessionmaker(bind=self.engine)
        self.session = Session()

    def tearDown(self):
        """
        Этот метод запускается ПОСЛЕ каждого теста.
        Здесь мы закрываем соединение.
        """
        self.session.close()
        # Удаляем таблицы (опционально для :memory:, но полезно для привычки)
        Base.metadata.drop_all(self.engine)

    def test_create_user(self):
        """Тест: создание пользователя"""
        # 1. Создаем объект
        new_user = User(name="Тестовый Иван", age=20)

        # 2. Добавляем в БД
        self.session.add(new_user)
        self.session.commit()

        # 3. Проверяем, что он там есть
        user_in_db = self.session.query(User).filter_by(name="Тестовый Иван").first()

        # Assert - это "утверждения". Если условие ложно, тест упадет.
        self.assertIsNotNone(user_in_db)
        self.assertEqual(user_in_db.age, 20)

    def test_update_user(self):
        """Тест: обновление данных пользователя"""
        # Сначала добавляем
        user = User(name="Борис", age=30)
        self.session.add(user)
        self.session.commit()

        # Теперь меняем возраст
        user.age = 31
        self.session.commit()

        # Проверяем обновление
        updated_user = self.session.query(User).filter_by(name="Борис").first()
        self.assertEqual(updated_user.age, 31)


if __name__ == '__main__':
    unittest.main()