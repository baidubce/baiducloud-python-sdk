"""
Request entity for UpdateTriggerRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_cfc.models.relation_configuration import RelationConfiguration


class UpdateTriggerRequest(AbstractModel):
    """
    Request entity for UpdateTriggerRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, target, source, relation_id=None, sid=None, data=None):
        """
        Initialize UpdateTriggerRequest request entity.

        :param relation_id: 从 ListTriggers 返回的对应关系中取得。更新定时触发器时使用该值定位规则。
        :type relation_id: str (optional)

        :param sid: 关联策略的语句 ID。
        :type sid: str (optional)

        :param target: 被触发函数的 BRN。API Gateway 触发器须使用 $LATEST 版本。
        :type target: str (required)

        :param source: 触发源。API Gateway 格式为 api-gateway/分组ID/API名称。
        :type source: str (required)

        :param data: data parameter
        :type data: RelationConfiguration (optional)
        """
        super().__init__()
        self.relation_id = relation_id
        self.sid = sid
        self.target = target
        self.source = source
        self.data = data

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
        if self.relation_id is not None:
            result['RelationId'] = self.relation_id
        if self.sid is not None:
            result['Sid'] = self.sid
        if self.target is not None:
            result['Target'] = self.target
        if self.source is not None:
            result['Source'] = self.source
        if self.data is not None:
            result['Data'] = self.data.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateTriggerRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('RelationId') is not None:
            self.relation_id = m.get('RelationId')
        if m.get('Sid') is not None:
            self.sid = m.get('Sid')
        if m.get('Target') is not None:
            self.target = m.get('Target')
        if m.get('Source') is not None:
            self.source = m.get('Source')
        if m.get('Data') is not None:
            self.data = RelationConfiguration().from_dict(m.get('Data'))
        return self
