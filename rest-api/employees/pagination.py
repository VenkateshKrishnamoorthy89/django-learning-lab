from rest_framework.pagination import PageNumberPagination
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.pagination import CursorPagination

from rest_framework.response import Response


class EmployeePageNumberPagination(
    PageNumberPagination
):

    page_size = 5

    page_size_query_param = "page_size"

    max_page_size = 100

    def get_paginated_response(self, data):

        return Response({

            "total_records": self.page.paginator.count,

            "total_pages": self.page.paginator.num_pages,

            "current_page": self.page.number,

            "page_size": self.page.paginator.per_page,

            "has_next": self.page.has_next(),

            "has_previous": self.page.has_previous(),

            "next": self.get_next_link(),

            "previous": self.get_previous_link(),

            "employees": data
        })
        
    
    def get_paginated_response_schema(self, schema):

        return {
            "type": "object",

            "required": [
                "total_records",
                "total_pages",
                "current_page",
                "page_size",
                "has_next",
                "has_previous",
                "next",
                "previous",
                "employees"
            ],

            "properties": {

                "total_records": {
                    "type": "integer"
                },

                "total_pages": {
                    "type": "integer"
                },

                "current_page": {
                    "type": "integer"
                },

                "page_size": {
                    "type": "integer"
                },

                "has_next": {
                    "type": "boolean"
                },

                "has_previous": {
                    "type": "boolean"
                },

                "next": {
                    "type": "string",
                    "format": "uri",
                    "nullable": True
                },

                "previous": {
                    "type": "string",
                    "format": "uri",
                    "nullable": True
                },

                "employees": schema
            }
        }
    
class EmployeeLimitOffsetPagination(
    LimitOffsetPagination
):

    default_limit = 5

    max_limit = 100
    
class EmployeeCursorPagination(
    CursorPagination
):

    page_size = 5

    ordering = "-id"
    
    
