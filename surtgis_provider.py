"""SurtGIS Processing Provider: registers all algorithms with QGIS."""

from qgis.core import QgsProcessingProvider

from .algorithms.terrain import TERRAIN_ALGORITHMS
from .algorithms.hydrology import HYDROLOGY_ALGORITHMS
from .algorithms.imagery import IMAGERY_ALGORITHMS
from .algorithms.utility import UTILITY_ALGORITHMS


class SurtGisProvider(QgsProcessingProvider):

    def loadAlgorithms(self):
        for alg_class in (
            TERRAIN_ALGORITHMS
            + HYDROLOGY_ALGORITHMS
            + IMAGERY_ALGORITHMS
            + UTILITY_ALGORITHMS
        ):
            self.addAlgorithm(alg_class())

    def id(self):
        return "surtgis"

    def name(self):
        return "SurtGIS"

    def longName(self):
        return "SurtGIS — High-Performance Geospatial Analysis (Rust)"

    def icon(self):
        from qgis.PyQt.QtGui import QIcon
        import os
        icon_path = os.path.join(os.path.dirname(__file__), "icon.png")
        if os.path.exists(icon_path):
            return QIcon(icon_path)
        return QgsProcessingProvider.icon(self)
