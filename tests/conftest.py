from datetime import timezone

import pytest
import pytest_asyncio
from faker import Faker
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from httpx import AsyncClient, ASGITransport

from app.models.Base import Base
from app.models.user import User
from app.models.task import Task
from app.database import get_db
from app.main import app
from app.enums.role import Role
from app.enums.task_status import TaskStatus
from app.core.auth import get_current_user, get_admin_user

#база
TEST_DATABASE_URL = 'postgresql+asyncpg://user_test:password_test@localhost:5555/task_db_test'

@pytest.fixture(scope='session')
def faker():
    return Faker(locale='ru_RU')

@pytest_asyncio.fixture
async def test_engine():
    engine = create_async_engine(TEST_DATABASE_URL)

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield engine

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

    await engine.dispose()

@pytest_asyncio.fixture
async def db_session(test_engine):
    async with test_engine.connect() as connection:
        transaction = await connection.begin()

        SessionLocal = sessionmaker(bind=connection, expire_on_commit=False, join_transaction_mode='create_savepoint', class_=AsyncSession)
        try:
            async with SessionLocal() as session:
                yield session
        finally:
            await session.close()
            await transaction.rollback()
            await connection.close()

#генератор данных
@pytest.fixture
def user_data_generator(faker):

    def generate_user_data(**overrides):
        base_data = {
            'name': faker.user_name(),
            'email': faker.unique.email(),
            'password': (faker.password()),
        }
        return {**base_data, **overrides}

    return generate_user_data

@pytest.fixture
def task_data_generator(faker):

    def generate_task_data(**overrides):
        base_data = {
            'name': faker.sentence(nb_words=4),
            'description': faker.text(max_nb_chars=200),
            'status': faker.random_element(elements=[TaskStatus.created, TaskStatus.completed, TaskStatus.in_progress]),
            'date_time': faker.date_time(tzinfo=timezone.utc),
        }
        return {**base_data, **overrides}

    return  generate_task_data

@pytest.fixture
def task_data_generator_iso_format(faker):

    def generate_task_data(**overrides):
        base_data = {
            'name': faker.sentence(nb_words=4),
            'description': faker.text(max_nb_chars=200),
            'status': faker.random_element(elements=["created", "completed", "in_progress"]),
            'date_time': faker.date_time(tzinfo=timezone.utc).isoformat(),
        }
        return {**base_data, **overrides}

    return  generate_task_data

#создание в базу
@pytest_asyncio.fixture
async def create_usual_user(db_session, user_data_generator):

    async def create_user(**override):
        data = user_data_generator()
        user = User(**data)
        db_session.add(user)
        await db_session.commit()
        await db_session.refresh(user)
        return user

    return create_user

@pytest_asyncio.fixture
async def create_admin_user(db_session, user_data_generator):

    async def create_user(**override):
        user_data = {
            'name': "admin",
            'email': "admin@example.com",
            'password': "admin",
            'role': Role.admin
        }
        user = User(**user_data)
        db_session.add(user)
        await db_session.commit()
        await db_session.refresh(user)
        return user

    return create_user

@pytest_asyncio.fixture
async def create_task(db_session, task_data_generator, created_user):

    async def create_task(**override):
        data = task_data_generator()
        task = Task(**data, user_id=created_user.id)
        db_session.add(task)
        await db_session.commit()
        await db_session.refresh(task)
        return task

    return create_task

#клиенты
@pytest_asyncio.fixture
async def client(db_session):
    async def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as test_client:
        yield test_client

    app.dependency_overrides.clear()

@pytest_asyncio.fixture
async def created_user(create_usual_user):
    return await create_usual_user()

@pytest_asyncio.fixture
def authenticated_client(client, created_user):

    def override_get_current_user():
        return created_user

    app.dependency_overrides[get_current_user] = override_get_current_user

    yield client

    app.dependency_overrides.pop(get_current_user, None)

@pytest_asyncio.fixture
async def created_admin_user(create_admin_user):
    return await create_admin_user()

@pytest_asyncio.fixture
def authenticated_admin_client(client, create_admin_user):

    def override_get_admin_user():
        return created_admin_user

    app.dependency_overrides[get_admin_user] = override_get_admin_user

    yield client

    app.dependency_overrides.pop(get_admin_user, None)