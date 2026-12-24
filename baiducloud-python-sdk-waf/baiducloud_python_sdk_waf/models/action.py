"""
Action information
"""


class Action:
    """
    Enum class for Action
    Allowed values: LOG, DENY, BLOCK_FORBIDDEN, SLIDER_CAPTCHA, STRICT_SLIDER_CAPTCHA, HUSC, SIGCHL, SOURCE_MARK
    """

    LOG = 'log'
    DENY = 'deny'
    BLOCK_FORBIDDEN = 'block_forbidden'
    SLIDER_CAPTCHA = 'slider_captcha'
    STRICT_SLIDER_CAPTCHA = 'strict_slider_captcha'
    HUSC = 'husc'
    SIGCHL = 'sigchl'
    SOURCE_MARK = 'source_mark'

    @staticmethod
    def is_valid(value):
        """Check if the value is valid for this enum"""
        valid_values = [
            'log',
            'deny',
            'block_forbidden',
            'slider_captcha',
            'strict_slider_captcha',
            'husc',
            'sigchl',
            'source_mark',
        ]
        return value in valid_values
