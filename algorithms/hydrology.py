"""Hydrology algorithms for SurtGIS QGIS Processing Provider."""

from qgis.core import QgsProcessingParameterEnum

from ..surtgis_algorithm import SurtGisRasterAlgorithm, SurtGisAlgorithm


class FillSinks(SurtGisRasterAlgorithm):
    def name(self): return "fillsinks"
    def displayName(self): return "Fill Sinks"
    def group(self): return "Hydrology"
    def groupId(self): return "hydrology"
    def surtgis_command(self): return "hydrology fill-sinks"
    def createInstance(self): return FillSinks()


class FlowDirection(SurtGisAlgorithm):
    METHOD = "METHOD"

    def name(self): return "flowdirection"
    def displayName(self): return "Flow Direction"
    def group(self): return "Hydrology"
    def groupId(self): return "hydrology"
    def surtgis_command(self): return "hydrology flow-direction"
    def createInstance(self): return FlowDirection()

    def initAlgorithm(self, config=None):
        from qgis.core import QgsProcessingParameterRasterLayer, QgsProcessingParameterRasterDestination
        self.addParameter(QgsProcessingParameterRasterLayer(self.INPUT, "Input DEM (filled)"))
        self.addParameter(QgsProcessingParameterRasterDestination(self.OUTPUT, "Output raster"))
        self.addParameter(QgsProcessingParameterEnum(
            self.METHOD, "Method",
            options=["d8", "dinf"],
            defaultValue=0,
        ))

    def build_args(self, parameters, context, feedback):
        input_layer = self.parameterAsRasterLayer(parameters, self.INPUT, context)
        output = self.parameterAsOutputLayer(parameters, self.OUTPUT, context)
        methods = ["d8", "dinf"]
        method = methods[self.parameterAsEnum(parameters, self.METHOD, context)]
        return [input_layer.source(), output, "--method", method]


class FlowAccumulation(SurtGisRasterAlgorithm):
    def name(self): return "flowaccumulation"
    def displayName(self): return "Flow Accumulation"
    def group(self): return "Hydrology"
    def groupId(self): return "hydrology"
    def surtgis_command(self): return "hydrology flow-accumulation"
    def createInstance(self): return FlowAccumulation()


class TWI(SurtGisRasterAlgorithm):
    def name(self): return "twi"
    def displayName(self): return "Topographic Wetness Index (TWI)"
    def group(self): return "Hydrology"
    def groupId(self): return "hydrology"
    def surtgis_command(self): return "hydrology twi"
    def createInstance(self): return TWI()


HYDROLOGY_ALGORITHMS = [FillSinks, FlowDirection, FlowAccumulation, TWI]
