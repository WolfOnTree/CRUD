import pytest

from app.models.user import User
from app.core.hash import verify_password


class TestUsers:
    @pytest.mark.asyncio
    async def test_create_user(self, client, user_data_generator):
        data = user_data_generator()

        response = await client.post('/users/', json=data)
        response2 = await client.post('/users/', json=data)
        assert response.status_code == 201
        body = response.json()
        assert body['email'] == data['email']
        assert body['name'] == data['name']
        assert body['id'] is not None
        assert response2.status_code == 409

    @pytest.mark.asyncio
    async def test_login(self, client, user_data_generator):
        data = user_data_generator()
        await client.post('/users/', json=data)
        response = await client.post(
            '/users/login',
            json={
                'email': data['email'],
                'password': data['password']
            })
        assert response.status_code == 200
        body = response.json()
        assert isinstance(body, str)
        assert body.count(".") == 2

    @pytest.mark.asyncio
    async def test_bearer(self, client, user_data_generator):
        response = await client.put('/users/me')
        response2 = await client.put('/users/')
        response3 = await client.delete('/users/me')
        response4 = await client.delete('/users/')

        assert response.status_code == 401
        assert response2.status_code == 401
        assert response3.status_code == 401
        assert response4.status_code == 401

    @pytest.mark.asyncio
    async def test_role_access(self, authenticated_client):
        response1 = await authenticated_client.put('/users/')
        response2 = await authenticated_client.delete('/users/')

        assert response1.status_code == 403
        assert response2.status_code == 403

    @pytest.mark.asyncio
    async def test_update_user_me(self, db_session, created_user, authenticated_client, user_data_generator):
        data = user_data_generator()
        #новые данные отличаются
        assert created_user.name != data['name']
        assert created_user.email != data['email']

        response = await authenticated_client.put('/users/me', json=data)
        assert response.status_code == 200

        #ответ соответствует новым данным
        response_data = response.json()
        assert response_data['name'] == data['name']
        assert response_data['email'] == data['email']

        #пользователь в базе соответствует новым данным
        await db_session.refresh(created_user)
        assert created_user.name == data['name']
        assert created_user.email == data['email']
        assert verify_password(data['password'], created_user.password)

    @pytest.mark.asyncio
    async def test_delete_user_me(self, db_session, created_user, authenticated_client):
        response = await authenticated_client.delete('/users/me')
        assert response.status_code == 204

        user = await db_session.get(User, created_user.id)
        assert user is None

    @pytest.mark.asyncio
    async def test_update_user(self, db_session, create_usual_user, authenticated_admin_client, user_data_generator):
        user = await create_usual_user()
        data = user_data_generator()
        # новые данные отличаются
        assert user.name != data['name']
        assert user.email != data['email']

        response = await authenticated_admin_client.put('/users/', json=data, params={'user_id': user.id})
        assert response.status_code == 200

        # ответ соответствует новым данным
        response_data = response.json()
        assert response_data['name'] == data['name']
        assert response_data['email'] == data['email']

        # пользователь в базе соответствует новым данным
        await db_session.refresh(user)
        assert user.name == data['name']
        assert user.email == data['email']
        assert verify_password(data['password'], user.password)

    @pytest.mark.asyncio
    async def test_delete_user(self, db_session, created_user, authenticated_admin_client):
        response = await authenticated_admin_client.delete('/users/', params={'user_id': created_user.id})
        assert response.status_code == 204

        user = await db_session.get(User, created_user.id,)
        assert user is None