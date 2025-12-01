from UserEntity import UserEntity
from UserMapper import UserMapper

entity = UserEntity(
    id=1,
    username="michael",
    email="test@example.com",
    password_hash="abc123hash"
)

dto = UserMapper.to_dto(entity)
print(dto.__dict__)

new_entity = UserMapper.to_entity(dto, "abc123hash")
print(new_entity.__dict__)
