"""
InstanceAbstract information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class InstanceAbstract(AbstractModel):
    """
    InstanceAbstract
    """

    def __init__(
        self,
        instance_id=None,
        instance_name=None,
        engine=None,
        engine_version=None,
        character_set_name=None,
        volume_capacity=None,
        memory_capacity=None,
        used_storage=None,
        instance_status=None,
        instance_create_time=None,
        instance_expire_time=None,
        instance_type=None,
        zone_names=None,
        payment_timing=None,
    ):
        """
        Initialize InstanceAbstract instance.

        :param instance_id:
        :type instance_id: str (optional)

        :param instance_name:
        :type instance_name: str (optional)

        :param engine:
        :type engine: str (optional)

        :param engine_version:
        :type engine_version: str (optional)

        :param character_set_name:
        :type character_set_name: str (optional)

        :param volume_capacity:
        :type volume_capacity: int (optional)

        :param memory_capacity:
        :type memory_capacity: float (optional)

        :param used_storage:
        :type used_storage: float (optional)

        :param instance_status:
        :type instance_status: str (optional)

        :param instance_create_time:
        :type instance_create_time: str (optional)

        :param instance_expire_time:
        :type instance_expire_time: str (optional)

        :param instance_type:
        :type instance_type: str (optional)

        :param zone_names:
        :type zone_names: List[str] (optional)

        :param payment_timing:
        :type payment_timing: str (optional)
        """
        super().__init__()
        self.instance_id = instance_id
        self.instance_name = instance_name
        self.engine = engine
        self.engine_version = engine_version
        self.character_set_name = character_set_name
        self.volume_capacity = volume_capacity
        self.memory_capacity = memory_capacity
        self.used_storage = used_storage
        self.instance_status = instance_status
        self.instance_create_time = instance_create_time
        self.instance_expire_time = instance_expire_time
        self.instance_type = instance_type
        self.zone_names = zone_names
        self.payment_timing = payment_timing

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
        if self.instance_id is not None:
            result['instanceId'] = self.instance_id
        if self.instance_name is not None:
            result['instanceName'] = self.instance_name
        if self.engine is not None:
            result['engine'] = self.engine
        if self.engine_version is not None:
            result['engineVersion'] = self.engine_version
        if self.character_set_name is not None:
            result['characterSetName'] = self.character_set_name
        if self.volume_capacity is not None:
            result['volumeCapacity'] = self.volume_capacity
        if self.memory_capacity is not None:
            result['memoryCapacity'] = self.memory_capacity
        if self.used_storage is not None:
            result['usedStorage'] = self.used_storage
        if self.instance_status is not None:
            result['instanceStatus'] = self.instance_status
        if self.instance_create_time is not None:
            result['instanceCreateTime'] = self.instance_create_time
        if self.instance_expire_time is not None:
            result['instanceExpireTime'] = self.instance_expire_time
        if self.instance_type is not None:
            result['instanceType'] = self.instance_type
        if self.zone_names is not None:
            result['zoneNames'] = self.zone_names
        if self.payment_timing is not None:
            result['paymentTiming'] = self.payment_timing
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InstanceAbstract

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('instanceName') is not None:
            self.instance_name = m.get('instanceName')
        if m.get('engine') is not None:
            self.engine = m.get('engine')
        if m.get('engineVersion') is not None:
            self.engine_version = m.get('engineVersion')
        if m.get('characterSetName') is not None:
            self.character_set_name = m.get('characterSetName')
        if m.get('volumeCapacity') is not None:
            self.volume_capacity = m.get('volumeCapacity')
        if m.get('memoryCapacity') is not None:
            self.memory_capacity = m.get('memoryCapacity')
        if m.get('usedStorage') is not None:
            self.used_storage = m.get('usedStorage')
        if m.get('instanceStatus') is not None:
            self.instance_status = m.get('instanceStatus')
        if m.get('instanceCreateTime') is not None:
            self.instance_create_time = m.get('instanceCreateTime')
        if m.get('instanceExpireTime') is not None:
            self.instance_expire_time = m.get('instanceExpireTime')
        if m.get('instanceType') is not None:
            self.instance_type = m.get('instanceType')
        if m.get('zoneNames') is not None:
            self.zone_names = m.get('zoneNames')
        if m.get('paymentTiming') is not None:
            self.payment_timing = m.get('paymentTiming')
        return self
