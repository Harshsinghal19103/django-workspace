from ..models import Faculty
from ..utility.data_validator import DataValidator
from django.core.paginator import Paginator


class FacultyDAO:

    def save(self, obj):
        print('faculty service orm save()')
        duplicate = self.find_by_email(obj.email)

        if obj.id > 0:
            duplicate = duplicate.exclude(id=obj.id)

        if duplicate.exists():
            raise Exception('Email already exist')

        if obj.id == 0:
            obj.id = None

        obj.save()

    def get(self, pk):
        print('faculty service orm get()')
        try:
            obj = Faculty.objects.get(id=pk)
            return obj
        except Faculty.DoesNotExist:
            return None

    def delete(self, id):
        print('faculty service orm delete()')
        obj = self.get(id)
        obj.delete()

    def find_by_email(self, email):
        print('faculty service orm find_by_email()')
        objs = Faculty.objects.filter(email=email)
        return objs

    def search(self, params):
        print('user service orm search()')

        page_no = int(params.get("page_no", 1))
        page_size = int(params.get('page_size', 0))

        query = Faculty.objects.all()

        value = params.get("first_name", '')
        if DataValidator.is_not_null(value):
            query = query.filter(first_name__istartswith=value.strip())

        if (page_size == 0):
            return query

        paginator = Paginator(query, page_size)

        page_obj = paginator.get_page(page_no)

        params["disable_next"] = not page_obj.has_next()
        params["disable_previous"] = not page_obj.has_previous()
        params["index"] = (page_no - 1) * page_size

        return page_obj
