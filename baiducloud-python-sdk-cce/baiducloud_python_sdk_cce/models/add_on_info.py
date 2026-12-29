"""
AddOnInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cce.models.meta import Meta

from baiducloud_python_sdk_cce.models.add_on_instance import AddOnInstance

from baiducloud_python_sdk_cce.models.add_on_instance import AddOnInstance


class AddOnInfo(AbstractModel):
    """
    AddOnInfo
    """

    def __init__(self, meta=None, instance=None, multi_instances=None):
        """
        Initialize AddOnInfo instance.

        :param meta: meta attribute
        :type meta: Meta (optional)

        :param instance: instance attribute
        :type instance: AddOnInstance (optional)

        :param multi_instances: 如果组件允许多实例部署，则为该组件全部部署实例。通常不会使用到该字段。
        :type multi_instances: List[AddOnInstance] (optional)
        """
        super().__init__()
        self.meta = meta
        self.instance = instance
        self.multi_instances = multi_instances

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
        if self.meta is not None:
            result['meta'] = self.meta.to_dict()
        if self.instance is not None:
            result['instance'] = self.instance.to_dict()
        if self.multi_instances is not None:
            result['multiInstances'] = [i.to_dict() for i in self.multi_instances]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AddOnInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('meta') is not None:
            self.meta = Meta().from_dict(m.get('meta'))
        if m.get('instance') is not None:
            self.instance = AddOnInstance().from_dict(m.get('instance'))
        if m.get('multiInstances') is not None:
            self.multi_instances = [AddOnInstance().from_dict(i) for i in m.get('multiInstances')]
        return self
