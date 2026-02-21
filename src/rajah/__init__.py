from importlib import metadata

try:
    __version__ = metadata.version("rajah")
except metadata.PackageNotFoundError:
    __version__ = "0.0.0"

__author__ = "Stephane Augier"

from rajah import aggregation as aggregation
from rajah import aggregation_functions as aggregation_functions
