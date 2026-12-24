"""
WafType information
"""


class WafType:
    """
    Enum class for WafType
    Allowed values: SAAS, NATIVE, CDN
    """

    SAAS = 'saas'
    NATIVE = 'native'
    CDN = 'cdn'

    @staticmethod
    def is_valid(value):
        """Check if the value is valid for this enum"""
        valid_values = ['saas', 'native', 'cdn']
        return value in valid_values
