"""Terrain analysis algorithms for SurtGIS QGIS Processing Provider."""

from qgis.core import (
    QgsProcessingParameterNumber,
    QgsProcessingParameterEnum,
    QgsProcessingParameterRasterLayer,
    QgsProcessingParameterRasterDestination,
)

from ..surtgis_algorithm import SurtGisRasterAlgorithm, SurtGisAlgorithm


class Slope(SurtGisRasterAlgorithm):
    def name(self): return "slope"
    def displayName(self): return "Slope"
    def group(self): return "Terrain"
    def groupId(self): return "terrain"
    def surtgis_command(self): return "terrain slope"
    def createInstance(self): return Slope()


class Aspect(SurtGisRasterAlgorithm):
    def name(self): return "aspect"
    def displayName(self): return "Aspect"
    def group(self): return "Terrain"
    def groupId(self): return "terrain"
    def surtgis_command(self): return "terrain aspect"
    def createInstance(self): return Aspect()


class Hillshade(SurtGisAlgorithm):
    AZIMUTH = "AZIMUTH"
    ALTITUDE = "ALTITUDE"

    def name(self): return "hillshade"
    def displayName(self): return "Hillshade"
    def group(self): return "Terrain"
    def groupId(self): return "terrain"
    def surtgis_command(self): return "terrain hillshade"
    def createInstance(self): return Hillshade()

    def initAlgorithm(self, config=None):
        self.addParameter(QgsProcessingParameterRasterLayer(self.INPUT, "Input DEM"))
        self.addParameter(QgsProcessingParameterRasterDestination(self.OUTPUT, "Output raster"))
        self.addParameter(QgsProcessingParameterNumber(
            self.AZIMUTH, "Sun azimuth (degrees)", type=QgsProcessingParameterNumber.Double,
            defaultValue=315.0, minValue=0, maxValue=360,
        ))
        self.addParameter(QgsProcessingParameterNumber(
            self.ALTITUDE, "Sun altitude (degrees)", type=QgsProcessingParameterNumber.Double,
            defaultValue=45.0, minValue=0, maxValue=90,
        ))

    def build_args(self, parameters, context, feedback):
        input_layer = self.parameterAsRasterLayer(parameters, self.INPUT, context)
        output = self.parameterAsOutputLayer(parameters, self.OUTPUT, context)
        azimuth = self.parameterAsDouble(parameters, self.AZIMUTH, context)
        altitude = self.parameterAsDouble(parameters, self.ALTITUDE, context)
        return [
            input_layer.source(), output,
            "--azimuth", str(azimuth),
            "--altitude", str(altitude),
        ]


class Curvature(SurtGisRasterAlgorithm):
    def name(self): return "curvature"
    def displayName(self): return "Curvature"
    def group(self): return "Terrain"
    def groupId(self): return "terrain"
    def surtgis_command(self): return "terrain curvature"
    def createInstance(self): return Curvature()


class TPI(SurtGisAlgorithm):
    RADIUS = "RADIUS"

    def name(self): return "tpi"
    def displayName(self): return "Topographic Position Index (TPI)"
    def group(self): return "Terrain"
    def groupId(self): return "terrain"
    def surtgis_command(self): return "terrain tpi"
    def createInstance(self): return TPI()

    def initAlgorithm(self, config=None):
        self.addParameter(QgsProcessingParameterRasterLayer(self.INPUT, "Input DEM"))
        self.addParameter(QgsProcessingParameterRasterDestination(self.OUTPUT, "Output raster"))
        self.addParameter(QgsProcessingParameterNumber(
            self.RADIUS, "Radius (cells)", type=QgsProcessingParameterNumber.Integer,
            defaultValue=10, minValue=1,
        ))

    def build_args(self, parameters, context, feedback):
        input_layer = self.parameterAsRasterLayer(parameters, self.INPUT, context)
        output = self.parameterAsOutputLayer(parameters, self.OUTPUT, context)
        radius = self.parameterAsInt(parameters, self.RADIUS, context)
        return [input_layer.source(), output, "--radius", str(radius)]


class TRI(SurtGisRasterAlgorithm):
    def name(self): return "tri"
    def displayName(self): return "Terrain Ruggedness Index (TRI)"
    def group(self): return "Terrain"
    def groupId(self): return "terrain"
    def surtgis_command(self): return "terrain tri"
    def createInstance(self): return TRI()


# All terrain algorithms for registration
TERRAIN_ALGORITHMS = [Slope, Aspect, Hillshade, Curvature, TPI, TRI]
