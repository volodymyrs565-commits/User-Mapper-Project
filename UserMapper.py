from UserEntity import UserEntity
from UserDTO import UserDTO

class UserMapper:
    @staticmethod
    def to_dto(entity: UserEntity) -> UserDTO:
        return UserDTO(
            id=entity.id,
            username=entity.username,
            email=entity.email
        )

    @staticmethod
    def to_entity(dto: UserDTO, password_hash: str) -> UserEntity:
        return UserEntity(
            id=dto.id,
            username=dto.username,
            email=dto.email,
            password_hash=password_hash
        )

    @staticmethod
    def to_dto_list(entities: list[UserEntity]) -> list[UserDTO]:
        return [UserMapper.to_dto(e) for e in entities]
