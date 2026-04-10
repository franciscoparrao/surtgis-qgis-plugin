"""Utility algorithms for SurtGIS QGIS Processing Provider."""

from qgis.core import (
    QgsProcessingParameterRasterLayer,
    QgsProcessingParameterRasterDestination,
    QgsProcessingParameterVectorLayer,
)

from ..surtgis_algorithm import SurtGisAlgorithm


class Clip(SurtGisAlgorithm):
    MASK = "MASK"

    def name(self): return "clip"
    def displayName(self): return "Clip Raster by Vector"
    def group(self): return "Utility"
    def groupId(self): return "utility"
    def surtgis_command(self): return "clip"
    def createInstance(self): return Clip()

    def initAlgorithm(self, config=None):
        self.addParameter(QgsProcessingParameterRasterLayer(self.INPUT, "Input raster"))
        self.addParameter(QgsProcessingParameterVectorLayer(self.MASK, "Mask layer"))
        self.addParameter(QgsProcessingParameterRasterDestination(self.OUTPUT, "Output raster"))

    def build_args(self, parameters, context, feedback):
        input_layer = self.parameterAsRasterLayer(parameters, self.INPUT, context)
        mask = self.parameterAsVectorLayer(parameters, self.MASK, context)
        output = self.parameterAsOutputLayer(parameters, self.OUTPUT, context)
        return [input_layer.source(), output, "--mask", mask.source()]


UTILITY_ALGORITHMS = [Clip]
