from qgis.core import QgsApplication

from .qgis_config import QgisConfig


class QgisClient:
    def __enter__(self):
        config = QgisConfig()
        QgsApplication.setPrefixPath(str(config.prefix_path), True)
        self.app = QgsApplication([], False)
        self.app.initQgis()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.app.exitQgis()
