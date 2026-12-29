from enum import Enum


class Method(Enum):
    AVG_ALL = "Calculate average PSD across all channels"
    AVG_CORRESPONDING = "Average gain on corresponding channels"
    MANUAL = "Choose channels manually"
