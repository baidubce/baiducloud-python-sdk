# -*- coding: utf-8 -*-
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

    def __init__(self, relation_id, target, source, data=None, sid=None):
        """
        Initialize UpdateTriggerRequest request entity.

        :param relation_id: 触发器Id
        :type relation_id: str (required)

        :param target: 函数BRN
        :type target: str (required)

        :param source: 触发源
        :type source: str (required)

        :param data: 触发器参数配置
        :type data: RelationConfiguration or dict (optional)
        """
        super(UpdateTriggerRequest, self).__init__()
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
        _map = super(UpdateTriggerRequest, self).to_dict()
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
            result['Data'] = self.data.to_dict() if hasattr(self.data, 'to_dict') else self.data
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
