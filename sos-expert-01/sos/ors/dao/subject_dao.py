from ..models import Subject
from ..utility.data_validator import DataValidator
from django.core.paginator import Paginator


class SubjectDAO:

    def save(self, obj):
        print('subject service orm save()')
        duplicate = self.find_by_name(obj.name)

        if obj.id > 0:
            duplicate = duplicate.exclude(id=obj.id)

        if duplicate.exists():
            raise Exception('subject name already exist')

        if obj.id == 0:
            obj.id = None

        obj.save()

    def get(self, pk):
        print('subject service orm get()')
        try:
            obj = Subject.objects.get(id=pk)
            return obj
        except Subject.DoesNotExist:
            return None

    def delete(self, id):
        print('subject service orm delete()')
        obj = self.get(id)
        obj.delete()

    def find_by_name(self, name):
        print('subject service orm find_by_name()')
        objs = Subject.objects.filter(name=name)
        return objs

    def search(self, params):
        print('subject service orm search()')

        page_no = int(params.get("page_no", 1))
        page_size = int(params.get('page_size', 0))

        query = Subject.objects.all()

        value = params.get("name", '')
        if DataValidator.is_not_null(value):
            query = query.filter(name__istartswith=value.strip())

        if (page_size == 0):
            return query

        paginator = Paginator(query, page_size)

        page_obj = paginator.get_page(page_no)

        params["disable_next"] = not page_obj.has_next()
        params["disable_previous"] = not page_obj.has_previous()
        params["index"] = (page_no - 1) * page_size

        return page_obj
