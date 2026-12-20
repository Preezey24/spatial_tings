from qgis.core import QgsGeometry

from clients.qgis.qgis_client import QgisClient
from processing.spatial_processor import SpatialProcessor

if __name__ == "__main__":
    with QgisClient():
        square = QgsGeometry.fromWkt("POLYGON ((0 0, 10 0, 10 10, 0 10, 0 0))")
        print(SpatialProcessor.area(square))
