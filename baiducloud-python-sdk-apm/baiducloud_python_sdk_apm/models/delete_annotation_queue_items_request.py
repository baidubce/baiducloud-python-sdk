"""
Request entity for DeleteAnnotationQueueItemsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DeleteAnnotationQueueItemsRequest(AbstractModel):
    """
    Request entity for DeleteAnnotationQueueItemsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, queue_id, item_ids):
        """
        Initialize DeleteAnnotationQueueItemsRequest request entity.

        :param queue_id: 队列 ID。
        :type queue_id: str (required)

        :param item_ids: 队列项id。
        :type item_ids: List[str] (required)
        """
        super().__init__()
        self.queue_id = queue_id
        self.item_ids = item_ids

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
        if self.item_ids is not None:
            result['itemIds'] = self.item_ids
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DeleteAnnotationQueueItemsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('queueId') is not None:
            self.queue_id = m.get('queueId')
        if m.get('itemIds') is not None:
            self.item_ids = m.get('itemIds')
        return self
