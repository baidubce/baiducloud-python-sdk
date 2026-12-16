"""
Array information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Array(AbstractModel):
    """
    Array
    """

    def __init__(
        self,
        name=None,
        value=None,
        uuid=None,
        instance_name=None,
        instance_id=None,
        instance_uuid=None,
        region=None,
        zone=None,
        status=None,
        create_time=None,
        apply_time=None,
        deleted=None,
        default_value=None,
        candidates=None,
        need_restart=None,
        modifiable=None,
        description_chinese=None,
        description_english=None,
    ):
        """
        Initialize Array instance.

        :param name:
        :type name: str (optional)

        :param value:
        :type value: str (optional)

        :param uuid: 应用记录 ID。
        :type uuid: str (optional)

        :param instance_name: 实例名称。
        :type instance_name: str (optional)

        :param instance_id: 实例 ID。
        :type instance_id: str (optional)

        :param instance_uuid: 实例 UUID。
        :type instance_uuid: str (optional)

        :param region: 实例所在地域。
        :type region: str (optional)

        :param zone: 实例所在可用区。
        :type zone: str (optional)

        :param status: 应用状态。取值：`applying`：应用中；`success`：成功；`failed`：失败。
        :type status: str (optional)

        :param create_time: 应用记录创建时间。
        :type create_time: str (optional)

        :param apply_time: 参数模板实际生效时间。状态为 `applying` 时为空。
        :type apply_time: str (optional)

        :param deleted: 实例是否已删除。
        :type deleted: bool (optional)

        :param default_value:
        :type default_value: str (optional)

        :param candidates:
        :type candidates: str (optional)

        :param need_restart:
        :type need_restart: bool (optional)

        :param modifiable:
        :type modifiable: bool (optional)

        :param description_chinese:
        :type description_chinese: str (optional)

        :param description_english:
        :type description_english: str (optional)
        """
        super().__init__()
        self.name = name
        self.value = value
        self.uuid = uuid
        self.instance_name = instance_name
        self.instance_id = instance_id
        self.instance_uuid = instance_uuid
        self.region = region
        self.zone = zone
        self.status = status
        self.create_time = create_time
        self.apply_time = apply_time
        self.deleted = deleted
        self.default_value = default_value
        self.candidates = candidates
        self.need_restart = need_restart
        self.modifiable = modifiable
        self.description_chinese = description_chinese
        self.description_english = description_english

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
        if self.value is not None:
            result['value'] = self.value
        if self.uuid is not None:
            result['uuid'] = self.uuid
        if self.instance_name is not None:
            result['instanceName'] = self.instance_name
        if self.instance_id is not None:
            result['instanceId'] = self.instance_id
        if self.instance_uuid is not None:
            result['instanceUuid'] = self.instance_uuid
        if self.region is not None:
            result['region'] = self.region
        if self.zone is not None:
            result['zone'] = self.zone
        if self.status is not None:
            result['status'] = self.status
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.apply_time is not None:
            result['applyTime'] = self.apply_time
        if self.deleted is not None:
            result['deleted'] = self.deleted
        if self.default_value is not None:
            result['defaultValue'] = self.default_value
        if self.candidates is not None:
            result['candidates'] = self.candidates
        if self.need_restart is not None:
            result['needRestart'] = self.need_restart
        if self.modifiable is not None:
            result['modifiable'] = self.modifiable
        if self.description_chinese is not None:
            result['descriptionChinese'] = self.description_chinese
        if self.description_english is not None:
            result['descriptionEnglish'] = self.description_english
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Array

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('value') is not None:
            self.value = m.get('value')
        if m.get('uuid') is not None:
            self.uuid = m.get('uuid')
        if m.get('instanceName') is not None:
            self.instance_name = m.get('instanceName')
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('instanceUuid') is not None:
            self.instance_uuid = m.get('instanceUuid')
        if m.get('region') is not None:
            self.region = m.get('region')
        if m.get('zone') is not None:
            self.zone = m.get('zone')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('applyTime') is not None:
            self.apply_time = m.get('applyTime')
        if m.get('deleted') is not None:
            self.deleted = m.get('deleted')
        if m.get('defaultValue') is not None:
            self.default_value = m.get('defaultValue')
        if m.get('candidates') is not None:
            self.candidates = m.get('candidates')
        if m.get('needRestart') is not None:
            self.need_restart = m.get('needRestart')
        if m.get('modifiable') is not None:
            self.modifiable = m.get('modifiable')
        if m.get('descriptionChinese') is not None:
            self.description_chinese = m.get('descriptionChinese')
        if m.get('descriptionEnglish') is not None:
            self.description_english = m.get('descriptionEnglish')
        return self
