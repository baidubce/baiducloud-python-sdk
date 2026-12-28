"""
Request entity for AddAnnotationQueueItemsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.annotation_trace import AnnotationTrace


class AddAnnotationQueueItemsRequest(AbstractModel):
    """
    Request entity for AddAnnotationQueueItemsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, queue_id, object_type, items):
        """
        Initialize AddAnnotationQueueItemsRequest request entity.

        :param queue_id: 目标标注队列 ID。
        :type queue_id: str (required)

        :param object_type: 标注对象类型，取 TRACE。
        :type object_type: str (required)

        :param items: Trace 列表中勾选的对象，至少一条。按传入的 ID 和起止时间入队，日志过期也可添加。
        :type items: List[AnnotationTrace] (required)
        """
        super().__init__()
        self.queue_id = queue_id
        self.object_type = object_type
        self.items = items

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
        if self.queue_id is not None:
            result['queueId'] = self.queue_id
        if self.object_type is not None:
            result['objectType'] = self.object_type
        if self.items is not None:
            result['items'] = [i.to_dict() for i in self.items]
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AddAnnotationQueueItemsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('queueId') is not None:
            self.queue_id = m.get('queueId')
        if m.get('objectType') is not None:
            self.object_type = m.get('objectType')
        if m.get('items') is not None:
            self.items = [AnnotationTrace().from_dict(i) for i in m.get('items')]
        return self
