"""
AccessPortConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class AccessPortConf(AbstractModel):
    """
    AccessPortConf
    """

    def __init__(self, name=None, container_port=None, service_port=None):
        """
        Initialize AccessPortConf instance.

        :param name: 系统生成的端口号名称
        :type name: str (optional)

        :param container_port: 容器暴露的端口号
        :type container_port: int (optional)

        :param service_port: 对应的访问端口号
        :type service_port: int (optional)
        """
        super().__init__()
        self.name = name
        self.container_port = container_port
        self.service_port = service_port

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.name is not None:
            result['name'] = self.name
        if self.container_port is not None:
            result['containerPort'] = self.container_port
        if self.service_port is not None:
            result['servicePort'] = self.service_port
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AccessPortConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('containerPort') is not None:
            self.container_port = m.get('containerPort')
        if m.get('servicePort') is not None:
            self.service_port = m.get('servicePort')
        return self
