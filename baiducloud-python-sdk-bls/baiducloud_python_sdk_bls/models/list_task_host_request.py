"""
Request entity for ListTaskHostRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ListTaskHostRequest(AbstractModel):
    """
    Request entity for ListTaskHostRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        task_id,
        instance_id_pattern=None,
        instance_name_pattern=None,
        instance_ip_pattern=None,
        status_pattern=None,
        group_id=None,
        offset=None,
        size=None,
        locale=None,
    ):
        """
        Initialize ListTaskHostRequest request entity.

        :param task_id: task_id parameter
        :type task_id: str (required)

        :param instance_id_pattern: instance_id_pattern parameter
        :type instance_id_pattern: str (optional)

        :param instance_name_pattern: instance_name_pattern parameter
        :type instance_name_pattern: str (optional)

        :param instance_ip_pattern: instance_ip_pattern parameter
        :type instance_ip_pattern: str (optional)

        :param status_pattern: status_pattern parameter
        :type status_pattern: str (optional)

        :param group_id: group_id parameter
        :type group_id: str (optional)

        :param offset: offset parameter
        :type offset: int (optional)

        :param size: size parameter
        :type size: int (optional)

        :param locale: locale parameter
        :type locale: str (optional)
        """
        super().__init__()
        self.task_id = task_id
        self.instance_id_pattern = instance_id_pattern
        self.instance_name_pattern = instance_name_pattern
        self.instance_ip_pattern = instance_ip_pattern
        self.status_pattern = status_pattern
        self.group_id = group_id
        self.offset = offset
        self.size = size
        self.locale = locale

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
        :rtype: ListTaskHostRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('taskID') is not None:
            self.task_id = m.get('taskID')
        if m.get('instanceIDPattern') is not None:
            self.instance_id_pattern = m.get('instanceIDPattern')
        if m.get('instanceNamePattern') is not None:
            self.instance_name_pattern = m.get('instanceNamePattern')
        if m.get('instanceIPPattern') is not None:
            self.instance_ip_pattern = m.get('instanceIPPattern')
        if m.get('statusPattern') is not None:
            self.status_pattern = m.get('statusPattern')
        if m.get('groupID') is not None:
            self.group_id = m.get('groupID')
        if m.get('offset') is not None:
            self.offset = m.get('offset')
        if m.get('size') is not None:
            self.size = m.get('size')
        if m.get('locale') is not None:
            self.locale = m.get('locale')
        return self
