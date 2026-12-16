"""
Request entity for ChangeTheInstanceComponentNameOfTheShardSetRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ChangeTheInstanceComponentNameOfTheShardSetRequest(AbstractModel):
    """
    Request entity for ChangeTheInstanceComponentNameOfTheShardSetRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, db_instance_id, node_id, node_name):
        """
        Initialize ChangeTheInstanceComponentNameOfTheShardSetRequest request entity.

        :param db_instance_id: db_instance_id parameter
        :type db_instance_id: str (required)

        :param node_id: node_id parameter
        :type node_id: str (required)

        :param node_name: 实例名，要求： 1）支持大小写字母、数字、汉字以及-\\_ /.等特殊字符，必须以字母开头； 2）长度限制为1~65。
        :type node_name: str (required)
        """
        super().__init__()
        self.db_instance_id = db_instance_id
        self.node_id = node_id
        self.node_name = node_name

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
        if self.node_name is not None:
            result['nodeName'] = self.node_name
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ChangeTheInstanceComponentNameOfTheShardSetRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbInstanceId') is not None:
            self.db_instance_id = m.get('dbInstanceId')
        if m.get('nodeId') is not None:
            self.node_id = m.get('nodeId')
        if m.get('nodeName') is not None:
            self.node_name = m.get('nodeName')
        return self
