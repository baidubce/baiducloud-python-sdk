"""
InstanceResource information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cce.models.cds_config import CDSConfig

from baiducloud_python_sdk_cce.models.ephemeral_disk_config import EphemeralDiskConfig


class InstanceResource(AbstractModel):
    """
    InstanceResource
    """

    def __init__(
        self,
        cpu=None,
        mem=None,
        root_disk_type=None,
        root_disk_size=None,
        local_disk_size=None,
        cds_list=None,
        ephemeral_disk_list=None,
        gpu_type=None,
        gpu_count=None,
        machine_spec=None,
        cpu_thread_config=None,
        numa_config=None,
    ):
        """
        Initialize InstanceResource instance.

        :param cpu: CPU 核数. 新建节点必须设置此字段
        :type cpu: int (optional)

        :param mem: 内存大小，单位GB. 新建节点必须设置此字段
        :type mem: int (optional)

        :param root_disk_type: root_disk_type attribute
        :type root_disk_type: str (optional)

        :param root_disk_size: 根磁盘大小，单位GB. 默认值为40
        :type root_disk_size: int (optional)

        :param local_disk_size: 本地磁盘大小，GPU 机器必须指定，单位 GB
        :type local_disk_size: int (optional)

        :param cds_list: CDS 列表，默认第一块盘作为 docker 和 kubelet 数据盘
        :type cds_list: List[CDSConfig] (optional)

        :param ephemeral_disk_list: CDS 列表，默认第一块盘作为 docker 和 kubelet 数据盘
        :type ephemeral_disk_list: List[EphemeralDiskConfig] (optional)

        :param gpu_type: gpu_type attribute
        :type gpu_type: str (optional)

        :param gpu_count: GPU 数量. 节点类型为G1时必须设定
        :type gpu_count: int (optional)

        :param machine_spec: 机器规格，必填参数
        :type machine_spec: str (optional)

        :param cpu_thread_config: cpu_thread_config attribute
        :type cpu_thread_config: str (optional)

        :param numa_config: numa_config attribute
        :type numa_config: str (optional)
        """
        super().__init__()
        self.cpu = cpu
        self.mem = mem
        self.root_disk_type = root_disk_type
        self.root_disk_size = root_disk_size
        self.local_disk_size = local_disk_size
        self.cds_list = cds_list
        self.ephemeral_disk_list = ephemeral_disk_list
        self.gpu_type = gpu_type
        self.gpu_count = gpu_count
        self.machine_spec = machine_spec
        self.cpu_thread_config = cpu_thread_config
        self.numa_config = numa_config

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
        if self.cpu is not None:
            result['cpu'] = self.cpu
        if self.mem is not None:
            result['mem'] = self.mem
        if self.root_disk_type is not None:
            result['rootDiskType'] = self.root_disk_type
        if self.root_disk_size is not None:
            result['rootDiskSize'] = self.root_disk_size
        if self.local_disk_size is not None:
            result['localDiskSize'] = self.local_disk_size
        if self.cds_list is not None:
            result['cdsList'] = [i.to_dict() for i in self.cds_list]
        if self.ephemeral_disk_list is not None:
            result['ephemeralDiskList'] = [i.to_dict() for i in self.ephemeral_disk_list]
        if self.gpu_type is not None:
            result['gpuType'] = self.gpu_type
        if self.gpu_count is not None:
            result['gpuCount'] = self.gpu_count
        if self.machine_spec is not None:
            result['machineSpec'] = self.machine_spec
        if self.cpu_thread_config is not None:
            result['cpuThreadConfig'] = self.cpu_thread_config
        if self.numa_config is not None:
            result['numaConfig'] = self.numa_config
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InstanceResource

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('cpu') is not None:
            self.cpu = m.get('cpu')
        if m.get('mem') is not None:
            self.mem = m.get('mem')
        if m.get('rootDiskType') is not None:
            self.root_disk_type = m.get('rootDiskType')
        if m.get('rootDiskSize') is not None:
            self.root_disk_size = m.get('rootDiskSize')
        if m.get('localDiskSize') is not None:
            self.local_disk_size = m.get('localDiskSize')
        if m.get('cdsList') is not None:
            self.cds_list = [CDSConfig().from_dict(i) for i in m.get('cdsList')]
        if m.get('ephemeralDiskList') is not None:
            self.ephemeral_disk_list = [EphemeralDiskConfig().from_dict(i) for i in m.get('ephemeralDiskList')]
        if m.get('gpuType') is not None:
            self.gpu_type = m.get('gpuType')
        if m.get('gpuCount') is not None:
            self.gpu_count = m.get('gpuCount')
        if m.get('machineSpec') is not None:
            self.machine_spec = m.get('machineSpec')
        if m.get('cpuThreadConfig') is not None:
            self.cpu_thread_config = m.get('cpuThreadConfig')
        if m.get('numaConfig') is not None:
            self.numa_config = m.get('numaConfig')
        return self
