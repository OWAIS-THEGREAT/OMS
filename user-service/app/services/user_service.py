from app.repository.user_repo import UserRepository
from app.core.security import hash_password, verify_password
from app.core.jwt import create_access_token


class UserService:

    @staticmethod
    async def signup(db, user_data):
        existing = await UserRepository.get_by_email(db, user_data.email)

        if existing:
            raise Exception("User already exists")

        hashed_password = hash_password(user_data.password)

        user_dict = user_data.dict()
        user_dict["password"] = hashed_password

        return await UserRepository.create(db, user_dict)

    @staticmethod
    async def login(db, user_data):
        user = await UserRepository.get_by_email(db, user_data.email)

        if not user:
            raise Exception("Invalid credentials")

        if not verify_password(user_data.password, user.password):
            raise Exception("Invalid credentials")

        token = create_access_token({"user_id": user.id})

        return {"access_token": token}