"""
SecurityGroupModel information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class SecurityGroupModel(AbstractModel):
    """
    SecurityGroupModel
    """

    def __init__(self, short_id=None, uuid=None, name=None, desc=None, vpc_id=None):
        """
        Initialize SecurityGroupModel instance.

        :param short_id: 安全组短 ID。
        :type short_id: str (optional)

        :param uuid: 安全组 UUID。
        :type uuid: str (optional)

        :param name: 安全组名称。
        :type name: str (optional)

        :param desc: 安全组描述。
        :type desc: str (optional)

        :param vpc_id: 安全组所属 VPC ID。
        :type vpc_id: str (optional)
        """
        super().__init__()
        self.short_id = short_id
        self.uuid = uuid
        self.name = name
        self.desc = desc
        self.vpc_id = vpc_id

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
        if self.short_id is not None:
            result['shortId'] = self.short_id
        if self.uuid is not None:
            result['uuid'] = self.uuid
        if self.name is not None:
            result['name'] = self.name
        if self.desc is not None:
            result['desc'] = self.desc
        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SecurityGroupModel

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('shortId') is not None:
            self.short_id = m.get('shortId')
        if m.get('uuid') is not None:
            self.uuid = m.get('uuid')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('desc') is not None:
            self.desc = m.get('desc')
        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')
        return self
