"""SurtGIS Processing Provider for QGIS."""


def classFactory(iface):
    from .surtgis_plugin import SurtGisPlugin
    return SurtGisPlugin(iface)
