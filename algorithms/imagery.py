"""Imagery/spectral index algorithms for SurtGIS QGIS Processing Provider."""

from qgis.core import (
    QgsProcessingParameterRasterLayer,
    QgsProcessingParameterRasterDestination,
)

from ..surtgis_algorithm import SurtGisAlgorithm


class TwoBandIndex(SurtGisAlgorithm):
    """Base for 2-band spectral indices (NDVI, NDWI, etc.)."""
    BAND1 = "BAND1"
    BAND2 = "BAND2"

    def band1_label(self): return "Band 1"
    def band2_label(self): return "Band 2"

    def initAlgorithm(self, config=None):
        self.addParameter(QgsProcessingParameterRasterLayer(self.BAND1, self.band1_label()))
        self.addParameter(QgsProcessingParameterRasterLayer(self.BAND2, self.band2_label()))
        self.addParameter(QgsProcessingParameterRasterDestination(self.OUTPUT, "Output raster"))

    def build_args(self, parameters, context, feedback):
        band1 = self.parameterAsRasterLayer(parameters, self.BAND1, context)
        band2 = self.parameterAsRasterLayer(parameters, self.BAND2, context)
        output = self.parameterAsOutputLayer(parameters, self.OUTPUT, context)
        return [band1.source(), band2.source(), output]


class NDVI(TwoBandIndex):
    def name(self): return "ndvi"
    def displayName(self): return "NDVI (Normalized Difference Vegetation Index)"
    def group(self): return "Imagery"
    def groupId(self): return "imagery"
    def surtgis_command(self): return "imagery ndvi"
    def band1_label(self): return "NIR band"
    def band2_label(self): return "Red band"
    def createInstance(self): return NDVI()


IMAGERY_ALGORITHMS = [NDVI]
