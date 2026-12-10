"""
Request entity for ListTaskRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ListTaskRequest(AbstractModel):
    """
    Request entity for ListTaskRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        task_id_pattern=None,
        task_name_pattern=None,
        log_store_name_pattern=None,
        log_store_name=None,
        project=None,
        task_status=None,
        only_task_status=None,
        order_by=None,
        order_dir=None,
        offset=None,
        size=None,
        tag_key=None,
        tag_value=None,
    ):
        """
        Initialize ListTaskRequest request entity.

        :param task_id_pattern: task_id_pattern parameter
        :type task_id_pattern: str (optional)

        :param task_name_pattern: task_name_pattern parameter
        :type task_name_pattern: str (optional)

        :param log_store_name_pattern: log_store_name_pattern parameter
        :type log_store_name_pattern: str (optional)

        :param log_store_name: log_store_name parameter
        :type log_store_name: str (optional)

        :param project: project parameter
        :type project: str (optional)

        :param task_status: task_status parameter
        :type task_status: str (optional)

        :param only_task_status: only_task_status parameter
        :type only_task_status: bool (optional)

        :param order_by: order_by parameter
        :type order_by: str (optional)

        :param order_dir: order_dir parameter
        :type order_dir: str (optional)

        :param offset: offset parameter
        :type offset: int (optional)

        :param size: size parameter
        :type size: int (optional)

        :param tag_key: tag_key parameter
        :type tag_key: str (optional)

        :param tag_value: tag_value parameter
        :type tag_value: str (optional)
        """
        super().__init__()
        self.task_id_pattern = task_id_pattern
        self.task_name_pattern = task_name_pattern
        self.log_store_name_pattern = log_store_name_pattern
        self.log_store_name = log_store_name
        self.project = project
        self.task_status = task_status
        self.only_task_status = only_task_status
        self.order_by = order_by
        self.order_dir = order_dir
        self.offset = offset
        self.size = size
        self.tag_key = tag_key
        self.tag_value = tag_value

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListTaskRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('taskIDPattern') is not None:
            self.task_id_pattern = m.get('taskIDPattern')
        if m.get('taskNamePattern') is not None:
            self.task_name_pattern = m.get('taskNamePattern')
        if m.get('logStoreNamePattern') is not None:
            self.log_store_name_pattern = m.get('logStoreNamePattern')
        if m.get('logStoreName') is not None:
            self.log_store_name = m.get('logStoreName')
        if m.get('project') is not None:
            self.project = m.get('project')
        if m.get('taskStatus') is not None:
            self.task_status = m.get('taskStatus')
        if m.get('onlyTaskStatus') is not None:
            self.only_task_status = m.get('onlyTaskStatus')
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('orderDir') is not None:
            self.order_dir = m.get('orderDir')
        if m.get('offset') is not None:
            self.offset = m.get('offset')
        if m.get('size') is not None:
            self.size = m.get('size')
        if m.get('tagKey') is not None:
            self.tag_key = m.get('tagKey')
        if m.get('tagValue') is not None:
            self.tag_value = m.get('tagValue')
        return self
