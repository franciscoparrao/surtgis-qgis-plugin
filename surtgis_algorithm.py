"""Base class for all SurtGIS Processing algorithms."""

import subprocess

from qgis.core import (
    QgsProcessingAlgorithm,
    QgsProcessingException,
    QgsProcessingParameterRasterLayer,
    QgsProcessingParameterRasterDestination,
    QgsProcessingParameterNumber,
    QgsProcessingParameterBoolean,
    QgsProcessingParameterEnum,
    QgsProcessingParameterBand,
)

from .surtgis_utils import find_surtgis_binary


class SurtGisAlgorithm(QgsProcessingAlgorithm):
    """Base class for SurtGIS algorithms.

    Subclasses only need to define:
    - name(), displayName(), group(), groupId()
    - surtgis_command() → e.g. "terrain slope"
    - initAlgorithm() → add parameters
    - build_args() → return CLI argument list
    """

    INPUT = "INPUT"
    OUTPUT = "OUTPUT"

    def surtgis_command(self):
        """Return the CLI subcommand (e.g. 'terrain slope')."""
        raise NotImplementedError

    def build_args(self, parameters, context, feedback):
        """Build CLI arguments from QGIS parameters.

        Must return a list of strings, e.g. ['input.tif', 'output.tif'].
        """
        raise NotImplementedError

    def processAlgorithm(self, parameters, context, feedback):
        binary = find_surtgis_binary()
        if not binary:
            raise QgsProcessingException(
                "SurtGIS binary not found. Install with: cargo install surtgis\n"
                "Or set the SURTGIS_BIN environment variable."
            )

        cmd_parts = self.surtgis_command().split()
        args = self.build_args(parameters, context, feedback)
        full_cmd = [binary] + cmd_parts + args

        feedback.pushConsoleInfo(f"Running: {' '.join(full_cmd)}")

        try:
            proc = subprocess.Popen(
                full_cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
            )
        except OSError as e:
            raise QgsProcessingException(f"Failed to start surtgis: {e}")

        for line in proc.stdout:
            if feedback.isCanceled():
                proc.kill()
                raise QgsProcessingException("Cancelled by user")
            text = line.decode("utf-8", errors="replace").strip()
            if text:
                feedback.pushConsoleInfo(text)

        returncode = proc.wait()
        if returncode != 0:
            raise QgsProcessingException(
                f"surtgis exited with code {returncode}"
            )

        output = self.parameterAsOutputLayer(parameters, self.OUTPUT, context)
        return {self.OUTPUT: output}

    def shortHelpString(self):
        return (
            f"SurtGIS: {self.displayName()}\n\n"
            f"CLI equivalent: surtgis {self.surtgis_command()}\n\n"
            "Requires the surtgis CLI binary (cargo install surtgis)."
        )

    def helpUrl(self):
        return "https://github.com/franciscoparrao/surtgis"


class SurtGisRasterAlgorithm(SurtGisAlgorithm):
    """Convenience base for single-input, single-output raster algorithms."""

    def initAlgorithm(self, config=None):
        self.addParameter(
            QgsProcessingParameterRasterLayer(self.INPUT, "Input raster")
        )
        self.addParameter(
            QgsProcessingParameterRasterDestination(self.OUTPUT, "Output raster")
        )

    def build_args(self, parameters, context, feedback):
        input_layer = self.parameterAsRasterLayer(parameters, self.INPUT, context)
        output = self.parameterAsOutputLayer(parameters, self.OUTPUT, context)
        return [input_layer.source(), output]
