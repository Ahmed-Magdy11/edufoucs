from beanie import PydanticObjectId

def oid_str(x) -> str:
    return str(x) if x is not None else None

def parse_oid(id_str: str) -> PydanticObjectId:
    return PydanticObjectId(id_str)
