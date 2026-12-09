from ..dao.college_dao import CollegeDAO


class CollegeService:

    def get_dao(self):
        return CollegeDAO()

    def save(self, obj):
        self.get_dao().save(obj)

    def get(self, pk):
        return self.get_dao().get(pk)

    def delete(self, id):
        self.get_dao().delete(id)

    def find_by_name(self, name):
        return self.get_dao().find_by_name(name)

    def search(self, params):
        return self.get_dao().search(params)
