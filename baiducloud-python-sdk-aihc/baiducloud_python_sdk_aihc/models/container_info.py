"""
ContainerInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.container_conf import ContainerConf

from baiducloud_python_sdk_aihc.models.container_status import ContainerStatus


class ContainerInfo(AbstractModel):
    """
    ContainerInfo
    """

    def __init__(self, container_id=None, container=None, status=None):
        """
        Initialize ContainerInfo instance.

        :param container_id: 系统生成的容器唯一ID，非容器名
        :type container_id: str (optional)

        :param container: container attribute
        :type container: ContainerConf (optional)

        :param status: status attribute
        :type status: ContainerStatus (optional)
        """
        super().__init__()
        self.container_id = container_id
        self.container = container
        self.status = status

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
        if self.container_id is not None:
            result['containerId'] = self.container_id
        if self.container is not None:
            result['container'] = self.container.to_dict()
        if self.status is not None:
            result['status'] = self.status.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ContainerInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('containerId') is not None:
            self.container_id = m.get('containerId')
        if m.get('container') is not None:
            self.container = ContainerConf().from_dict(m.get('container'))
        if m.get('status') is not None:
            self.status = ContainerStatus().from_dict(m.get('status'))
        return self
