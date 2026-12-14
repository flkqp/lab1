from fastapi import APIRouter


class CustomRouter(APIRouter):
    def __init__(self, prefix: str, name: str, description: str):
        super().__init__(prefix=prefix, tags=[name])
        self.documentation = {'name': name, 'description': description}
