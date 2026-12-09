from ..dao.user_dao import UserDAO
from ..models import User


class UserService:

    def get_dao(self):
        return UserDAO()

    def save(self, obj):
        self.get_dao().save(obj)

    def get(self, pk):
        return self.get_dao().get(pk)

    def delete(self, id):
        self.get_dao().delete(id)

    def find_by_login(self, login_id):
        return self.get_dao().find_by_login(login_id)

    def authenticate(self, login_id, password):
        print('user service orm authenticate()')
        query = User.objects.all()

        query = query.filter(login_id=login_id.strip())
        query = query.filter(password=password.strip())

        if len(query) > 0:
            return query.first()
        else:
            return None

    def search(self, params):
        return self.get_dao().search(params)
