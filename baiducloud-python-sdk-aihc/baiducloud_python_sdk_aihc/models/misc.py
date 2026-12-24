"""
Misc information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.pd_mode import PDMode

from baiducloud_python_sdk_aihc.models.kv_cache import KVCache

from baiducloud_python_sdk_aihc.models.mig_conf import MigConf


class Misc(AbstractModel):
    """
    Misc
    """

    def __init__(
        self,
        pod_labels=None,
        pod_annotations=None,
        grace_period_sec=None,
        fed_pods_per_ins=None,
        enable_rdma=None,
        pd_mode=None,
        kv_cache=None,
        mig=None,
    ):
        """
        Initialize Misc instance.

        :param pod_labels: 选填。Kubernetes Pod labels，以JSON对象设置多个键值；禁止覆盖平台保留的key
        :type pod_labels: Dict[str, str] (optional)

        :param pod_annotations: 选填。kubernetes pod Annotations；禁止覆盖平台保留的key
        :type pod_annotations: Dict[str, str] (optional)

        :param grace_period_sec: 选填。优雅退出时间，单位秒，>=0；当前OpenAPI省略时按0传递，需30秒时请显式填写30
        :type grace_period_sec: int (optional)

        :param fed_pods_per_ins: fed_pods_per_ins attribute
        :type fed_pods_per_ins: int (optional)

        :param enable_rdma: 选填。是否启用rdma
        :type enable_rdma: bool (optional)

        :param pd_mode: pd_mode attribute
        :type pd_mode: PDMode (optional)

        :param kv_cache: kv_cache attribute
        :type kv_cache: KVCache (optional)

        :param mig: mig attribute
        :type mig: MigConf (optional)
        """
        super().__init__()
        self.pod_labels = pod_labels
        self.pod_annotations = pod_annotations
        self.grace_period_sec = grace_period_sec
        self.fed_pods_per_ins = fed_pods_per_ins
        self.enable_rdma = enable_rdma
        self.pd_mode = pd_mode
        self.kv_cache = kv_cache
        self.mig = mig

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
        if self.pod_labels is not None:
            result['podLabels'] = self.pod_labels
        if self.pod_annotations is not None:
            result['podAnnotations'] = self.pod_annotations
        if self.grace_period_sec is not None:
            result['gracePeriodSec'] = self.grace_period_sec
        if self.fed_pods_per_ins is not None:
            result['fedPodsPerIns'] = self.fed_pods_per_ins
        if self.enable_rdma is not None:
            result['enableRDMA'] = self.enable_rdma
        if self.pd_mode is not None:
            result['pdMode'] = self.pd_mode.to_dict()
        if self.kv_cache is not None:
            result['kvCache'] = self.kv_cache.to_dict()
        if self.mig is not None:
            result['mig'] = self.mig.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Misc

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('podLabels') is not None:
            self.pod_labels = m.get('podLabels')
        if m.get('podAnnotations') is not None:
            self.pod_annotations = m.get('podAnnotations')
        if m.get('gracePeriodSec') is not None:
            self.grace_period_sec = m.get('gracePeriodSec')
        if m.get('fedPodsPerIns') is not None:
            self.fed_pods_per_ins = m.get('fedPodsPerIns')
        if m.get('enableRDMA') is not None:
            self.enable_rdma = m.get('enableRDMA')
        if m.get('pdMode') is not None:
            self.pd_mode = PDMode().from_dict(m.get('pdMode'))
        if m.get('kvCache') is not None:
            self.kv_cache = KVCache().from_dict(m.get('kvCache'))
        if m.get('mig') is not None:
            self.mig = MigConf().from_dict(m.get('mig'))
        return self
