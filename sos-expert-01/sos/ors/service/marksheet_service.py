from ..dao.marksheet_dao import MarksheetDAO


class MarksheetService:

    def get_dao(self):
        return MarksheetDAO()

    def save(self, obj):
        self.get_dao().save(obj)

    def get(self, pk):
        return self.get_dao().get(pk)

    def delete(self, id):
        self.get_dao().delete(id)

    def find_by_roll_number(self, roll_number):
        return self.get_dao().find_by_roll_number(roll_number)

    def search(self, params):
        return self.get_dao().search(params)
