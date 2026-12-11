from django.contrib.auth import login

from .base_service import BaseService
from ..dao.user_dao import UserDAO
from ..models import User


class UserService(BaseService):

    def get_dao(self):
        return UserDAO()

    def authenticate(self, login_id, password):
        users = self.get_dao().find_by_unique_key('login_id', login_id)

        user = users.first()

        if user and user.password == password:
            return user

        return None

    def forgot_password(self, login_id):
        users = self.get_dao().find_by_unique_key('login_id', login_id)

        user = users.first()

        if user:
            return user

        return None

    def change_password(self, user_id, old_password, new_password):
        user = self.get(user_id)

        if user:
            if user.password == old_password:
                user.password = new_password
                self.save(user)
            else:
                raise Exception('Old Password is Incorrect')
        else:
            raise Exception("Old Password is Incorrect")

    def user_register(self,obj):
        self.save(obj)
