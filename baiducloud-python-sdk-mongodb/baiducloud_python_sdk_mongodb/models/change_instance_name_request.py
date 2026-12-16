"""
Request entity for ChangeInstanceNameRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ChangeInstanceNameRequest(AbstractModel):
    """
    Request entity for ChangeInstanceNameRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, db_instance_id, db_instance_name):
        """
        Initialize ChangeInstanceNameRequest request entity.

        :param db_instance_id: db_instance_id parameter
        :type db_instance_id: str (required)

        :param db_instance_name: 实例名，要求： 1）支持大小写字母、数字、汉字以及-\\_ /.等特殊字符，必须以字母开头； 2）长度限制为1~65。
        :type db_instance_name: str (required)
        """
        super().__init__()
        self.db_instance_id = db_instance_id
        self.db_instance_name = db_instance_name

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
        if self.db_instance_name is not None:
            result['dbInstanceName'] = self.db_instance_name
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ChangeInstanceNameRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbInstanceId') is not None:
            self.db_instance_id = m.get('dbInstanceId')
        if m.get('dbInstanceName') is not None:
            self.db_instance_name = m.get('dbInstanceName')
        return self
