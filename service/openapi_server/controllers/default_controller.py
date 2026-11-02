from flask import request
from typing import Dict
from typing import Tuple
from typing import Union

from openapi_server.models.api_error import ApiError  # noqa: E501
from openapi_server.models.task import Task  # noqa: E501
from openapi_server.models.task_input import TaskInput  # noqa: E501
from openapi_server import util


def create_task(body):  # noqa: E501
    """Создать задачу

     # noqa: E501

    :param task_input: 
    :type task_input: dict | bytes

    :rtype: Union[Task, Tuple[Task, int], Tuple[Task, int, Dict[str, str]]
    """
    task_input = body
    if request.is_json:
        task_input = TaskInput.from_dict(request.get_json())  # noqa: E501
    return 'do some magic!'


def delete_task(task_id):  # noqa: E501
    """Удалить задачу

     # noqa: E501

    :param task_id: Идентификатор задачи
    :type task_id: int

    :rtype: Union[None, Tuple[None, int], Tuple[None, int, Dict[str, str]]
    """
    return 'do some magic!'


def get_task(task_id):  # noqa: E501
    """Получить одну задачу

     # noqa: E501

    :param task_id: Идентификатор задачи
    :type task_id: int

    :rtype: Union[Task, Tuple[Task, int], Tuple[Task, int, Dict[str, str]]
    """
    return 'do some magic!'


def list_tasks(completed=None):  # noqa: E501
    """Получить список задач

     # noqa: E501

    :param completed: Фильтр по выполнению. Если не указан, вернуть все задачи.
    :type completed: bool

    :rtype: Union[List[Task], Tuple[List[Task], int], Tuple[List[Task], int, Dict[str, str]]
    """
    return 'do some magic!'


def update_task(task_id, body):  # noqa: E501
    """Полностью заменить данные задачи

     # noqa: E501

    :param task_id: Идентификатор задачи
    :type task_id: int
    :param task_input: 
    :type task_input: dict | bytes

    :rtype: Union[Task, Tuple[Task, int], Tuple[Task, int, Dict[str, str]]
    """
    task_input = body
    if request.is_json:
        task_input = TaskInput.from_dict(request.get_json())  # noqa: E501
    return 'do some magic!'
