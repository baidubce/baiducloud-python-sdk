# -*- coding: utf-8 -*-
"""
Relation information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cfc.models.relation_configuration import RelationConfiguration


class Relation(AbstractModel):
    """
    Relation
    """

    def __init__(self, relation_id=None, sid=None, source=None, target=None, data=None):
        """
        Initialize Relation instance.

        :param relation_id: 触发器 ID
        :type relation_id: str (optional)

        :param sid: 关联策略的 statement-id
        :type sid: str (optional)

        :param source: 触发源
        :type source: str (optional)

        :param target: 触发函数 BRN
        :type target: str (optional)

        :param data: data attribute
        :type data: RelationConfiguration (optional)
        """
        super(Relation, self).__init__()
        self.relation_id = relation_id
        self.sid = sid
        self.source = source
        self.target = target
        self.data = data

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super(Relation, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.relation_id is not None:
            result['RelationId'] = self.relation_id
        if self.sid is not None:
            result['Sid'] = self.sid
        if self.source is not None:
            result['Source'] = self.source
        if self.target is not None:
            result['Target'] = self.target
        if self.data is not None:
            result['Data'] = self.data.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Relation

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('RelationId') is not None:
            self.relation_id = m.get('RelationId')
        if m.get('Sid') is not None:
            self.sid = m.get('Sid')
        if m.get('Source') is not None:
            self.source = m.get('Source')
        if m.get('Target') is not None:
            self.target = m.get('Target')
        if m.get('Data') is not None:
            self.data = RelationConfiguration().from_dict(m.get('Data'))
        return self
