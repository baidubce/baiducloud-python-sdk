"""
ClusterPage information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cce.models.cluster import Cluster


class ClusterPage(AbstractModel):
    """
    ClusterPage
    """

    def __init__(
        self,
        keyword_type=None,
        keyword=None,
        order_by=None,
        order=None,
        page_no=None,
        page_size=None,
        total_count=None,
        cluster_list=None,
    ):
        """
        Initialize ClusterPage instance.

        :param keyword_type: 集群模糊查询字段，可选 [ clusterName, clusterID ]
        :type keyword_type: str (optional)

        :param keyword: 查询关键词
        :type keyword: str (optional)

        :param order_by: 集群查询排序字段，可选 [ clusterName, clusterID, createdAt ]
        :type order_by: str (optional)

        :param order: 排序方式，可选 [ ASC, DESC ]
        :type order: str (optional)

        :param page_no: 页码
        :type page_no: int (optional)

        :param page_size: 单页结果数
        :type page_size: int (optional)

        :param total_count: 集群总数量
        :type total_count: int (optional)

        :param cluster_list: 查询到的集群列表
        :type cluster_list: List[Cluster] (optional)
        """
        super().__init__()
        self.keyword_type = keyword_type
        self.keyword = keyword
        self.order_by = order_by
        self.order = order
        self.page_no = page_no
        self.page_size = page_size
        self.total_count = total_count
        self.cluster_list = cluster_list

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
        if self.keyword_type is not None:
            result['keywordType'] = self.keyword_type
        if self.keyword is not None:
            result['keyword'] = self.keyword
        if self.order_by is not None:
            result['orderBy'] = self.order_by
        if self.order is not None:
            result['order'] = self.order
        if self.page_no is not None:
            result['pageNo'] = self.page_no
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        if self.cluster_list is not None:
            result['clusterList'] = [i.to_dict() for i in self.cluster_list]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ClusterPage

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keywordType') is not None:
            self.keyword_type = m.get('keywordType')
        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('order') is not None:
            self.order = m.get('order')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        if m.get('clusterList') is not None:
            self.cluster_list = [Cluster().from_dict(i) for i in m.get('clusterList')]
        return self
