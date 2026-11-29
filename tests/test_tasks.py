from datetime import datetime

import pytest

from app.models.task import Task


class TestTasks:
    @pytest.mark.asyncio
    async def test_bearer(self, client):
        response = await client.post('/tasks/')
        response2 = await client.get('/tasks/all')
        response3 = await client.put('/tasks/')
        response4 = await client.patch('/tasks/')
        response5 = await client.delete('/tasks/')

        assert response.status_code == 401
        assert response2.status_code == 401
        assert response3.status_code == 401
        assert response4.status_code == 401
        assert response5.status_code == 401

    @pytest.mark.asyncio
    async def test_create_task(self, task_data_generator_iso_format, authenticated_client):
        data = task_data_generator_iso_format()
        response = await authenticated_client.post('/tasks/', json=data)

        assert response.status_code == 201
        body = response.json()
        assert body['id'] is not None

    @pytest.mark.asyncio
    async def test_get_task(self, created_user, create_task, authenticated_client):
        task = await create_task()
        response = await authenticated_client.get('/tasks/', params={'task_id': task.id})
        response2 = await authenticated_client.get('/tasks/', params={'task_id': 0})

        assert response.status_code == 200
        assert response2.status_code == 404
        body = response.json()

        assert body['name'] == task.name
        assert body['description'] == task.description
        assert body['status'] == task.status
        assert datetime.fromisoformat(body['date_time']) == task.date_time

    @pytest.mark.asyncio
    async def test_get_many_task(self, created_user, create_task, authenticated_client):
        for i in range(5):
            task = await create_task()
        response = await authenticated_client.get('/tasks/all')

        assert response.status_code == 200
        body = response.json()
        assert len(body) == 5

    @pytest.mark.asyncio
    async def test_put_task(self,db_session, created_user, create_task, authenticated_client, task_data_generator, task_data_generator_iso_format):
        data = task_data_generator_iso_format()
        task = await create_task()
        # новые данные отличаются
        assert task.name != data['name']
        assert task.description != data['description']
        assert task.date_time != datetime.fromisoformat(data['date_time'])

        response = await authenticated_client.put('/tasks/', json=data, params={'task_id': task.id})
        assert response.status_code == 200

        # ответ соответствует новым данным
        response_data = response.json()
        assert response_data['name'] == data['name']
        assert response_data['description'] == data['description']
        assert response_data['status'] == data['status']
        assert datetime.fromisoformat(response_data['date_time'].replace('Z', '+00:00')) == datetime.fromisoformat(data['date_time'])

        # задача в базе соответствует новым данным
        await db_session.refresh(task)
        assert task.name == data['name']
        assert task.description == data['description']
        assert task.status == data['status']
        assert task.date_time == datetime.fromisoformat(data['date_time'])

    @pytest.mark.asyncio
    async def test_delete_task(self, db_session, created_user, create_task, authenticated_client):
        task = await create_task()
        response = await authenticated_client.delete('/tasks/', params={'task_id': task.id})
        assert response.status_code == 204

        task = await db_session.get(Task, task.id)
        assert task is None