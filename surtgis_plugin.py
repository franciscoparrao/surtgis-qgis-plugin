"""Main plugin class for SurtGIS QGIS integration."""

from qgis.core import QgsApplication
from .surtgis_provider import SurtGisProvider


class SurtGisPlugin:
    def __init__(self, iface):
        self.iface = iface
        self.provider = None

    def initProcessing(self):
        self.provider = SurtGisProvider()
        QgsApplication.processingRegistry().addProvider(self.provider)

    def initGui(self):
        self.initProcessing()

    def unload(self):
        if self.provider:
            QgsApplication.processingRegistry().removeProvider(self.provider)
