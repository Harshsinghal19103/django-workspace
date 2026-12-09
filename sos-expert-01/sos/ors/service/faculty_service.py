from ..dao.faculty_dao import FacultyDAO


class FacultyService:

    def get_dao(self):
        return FacultyDAO()

    def save(self, obj):
        self.get_dao().save(obj)

    def get(self, pk):
        return self.get_dao().get(pk)

    def delete(self, id):
        self.get_dao().delete(id)

    def find_by_login(self, email):
        return self.get_dao().find_by_email(email)

    def search(self, params):
        return self.get_dao().search(params)
