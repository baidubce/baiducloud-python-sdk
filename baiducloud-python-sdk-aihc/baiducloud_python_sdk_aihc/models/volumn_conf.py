"""
VolumnConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.pfs_config import PFSConfig

from baiducloud_python_sdk_aihc.models.host_path_config import HostPathConfig

from baiducloud_python_sdk_aihc.models.bos_config import BOSConfig

from baiducloud_python_sdk_aihc.models.cfs_config import CFSConfig

from baiducloud_python_sdk_aihc.models.cds_config import CDSConfig

from baiducloud_python_sdk_aihc.models.data_set_config import DataSetConfig

from baiducloud_python_sdk_aihc.models.nfs_config import NFSConfig

from baiducloud_python_sdk_aihc.models.pfsl3_config import PFSL3Config


class VolumnConf(AbstractModel):
    """
    VolumnConf
    """

    def __init__(
        self,
        volume_type=None,
        volumn_name=None,
        dynamic=None,
        pfs=None,
        hostpath=None,
        bos=None,
        cfs=None,
        cds=None,
        dataset=None,
        nfs=None,
        pfsl3=None,
    ):
        """
        Initialize VolumnConf instance.

        :param volume_type: volume_type attribute
        :type volume_type: str (optional)

        :param volumn_name: volumn_name attribute
        :type volumn_name: str (optional)

        :param dynamic: 选填。是否动态挂载（不创建PV，由StorageClass动态创建），默认false
        :type dynamic: bool (optional)

        :param pfs: pfs attribute
        :type pfs: PFSConfig (optional)

        :param hostpath: hostpath attribute
        :type hostpath: HostPathConfig (optional)

        :param bos: bos attribute
        :type bos: BOSConfig (optional)

        :param cfs: cfs attribute
        :type cfs: CFSConfig (optional)

        :param cds: cds attribute
        :type cds: CDSConfig (optional)

        :param dataset: dataset attribute
        :type dataset: DataSetConfig (optional)

        :param nfs: nfs attribute
        :type nfs: NFSConfig (optional)

        :param pfsl3: pfsl3 attribute
        :type pfsl3: PFSL3Config (optional)
        """
        super().__init__()
        self.volume_type = volume_type
        self.volumn_name = volumn_name
        self.dynamic = dynamic
        self.pfs = pfs
        self.hostpath = hostpath
        self.bos = bos
        self.cfs = cfs
        self.cds = cds
        self.dataset = dataset
        self.nfs = nfs
        self.pfsl3 = pfsl3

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
        if self.volume_type is not None:
            result['volumeType'] = self.volume_type
        if self.volumn_name is not None:
            result['volumnName'] = self.volumn_name
        if self.dynamic is not None:
            result['dynamic'] = self.dynamic
        if self.pfs is not None:
            result['pfs'] = self.pfs.to_dict()
        if self.hostpath is not None:
            result['hostpath'] = self.hostpath.to_dict()
        if self.bos is not None:
            result['bos'] = self.bos.to_dict()
        if self.cfs is not None:
            result['cfs'] = self.cfs.to_dict()
        if self.cds is not None:
            result['cds'] = self.cds.to_dict()
        if self.dataset is not None:
            result['dataset'] = self.dataset.to_dict()
        if self.nfs is not None:
            result['nfs'] = self.nfs.to_dict()
        if self.pfsl3 is not None:
            result['pfsl3'] = self.pfsl3.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: VolumnConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('volumeType') is not None:
            self.volume_type = m.get('volumeType')
        if m.get('volumnName') is not None:
            self.volumn_name = m.get('volumnName')
        if m.get('dynamic') is not None:
            self.dynamic = m.get('dynamic')
        if m.get('pfs') is not None:
            self.pfs = PFSConfig().from_dict(m.get('pfs'))
        if m.get('hostpath') is not None:
            self.hostpath = HostPathConfig().from_dict(m.get('hostpath'))
        if m.get('bos') is not None:
            self.bos = BOSConfig().from_dict(m.get('bos'))
        if m.get('cfs') is not None:
            self.cfs = CFSConfig().from_dict(m.get('cfs'))
        if m.get('cds') is not None:
            self.cds = CDSConfig().from_dict(m.get('cds'))
        if m.get('dataset') is not None:
            self.dataset = DataSetConfig().from_dict(m.get('dataset'))
        if m.get('nfs') is not None:
            self.nfs = NFSConfig().from_dict(m.get('nfs'))
        if m.get('pfsl3') is not None:
            self.pfsl3 = PFSL3Config().from_dict(m.get('pfsl3'))
        return self
