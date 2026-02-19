import unittest
from datetime import datetime
from user import User
from user_service import UserService
from user_util import UserUtil

class TestUserService(unittest.TestCase):

    def setUp(self):
        # очищаем словарь перед каждым тестом
        UserService.users = {}

        from datetime import datetime
        self.user = User(123, "Jane", "Smith", datetime(1995, 5, 15))
        UserService.add_user(self.user)

    def test_add_user(self):
        self.assertEqual(UserService.get_number(), 1)

    def test_find_user(self):
        user = UserService.find_user(123)
        self.assertIsNotNone(user)
        self.assertEqual(user.name, "Jane")

    def test_delete_user(self):
        UserService.delete_user(123)
        self.assertEqual(UserService.get_number(), 0)


