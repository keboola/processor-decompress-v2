import logging
import glob
import os

from keboola.component.base import ComponentBase
from keboola.component.exceptions import UserException

from decompress import Decompressor
from configuration import Configuration


class Component(ComponentBase):
    """
    Extends base class for general Python components. Initializes the CommonInterface
    and performs configuration validation.

    For easier debugging the data folder is picked up by default from `../data` path,
    relative to working directory.

    If `debug` parameter is present in the `config.json`, the default logger is set to verbose DEBUG mode.
    """

    def __init__(self):
        super().__init__()
        self.params = Configuration(**self.configuration.parameters)
        self.graceful = self.params.graceful if self.params.graceful else False
        self.compression_type = self.params.compression_type if self.params.compression_type else None
        self.zlib_window_size = self.params.zlib_window_size if self.params.zlib_window_size else None
        self.password = self.params.password_7z if self.params.password_7z else None
        self.remove_ext = self.params.remove_extension if self.params.remove_extension else False
        self.to_folder = self.params.to_folder if self.params.to_folder else True

    def run(self):
        """
        Main execution code
        """
        logging.info("Extraction starting.")

        d = Decompressor(
            password=self.password,
            graceful=self.graceful,
            zlib_window_size=self.zlib_window_size
        )
        try:
            for file in self._get_in_files():
                file_out_path = self._get_out_path(file, self.to_folder, self.remove_ext)

                if file.lower().endswith(".manifest"):
                    continue

                d.run_decompressor(file, file_out_path, self.compression_type)
        finally:
            # Unregistering formats is here for easier tests writing.
            d.unregister_formats()

        logging.info("Extraction done.")

    def _get_in_files(self) -> list[str]:
        files = glob.glob(os.path.join(self.files_in_path, "**/*"), recursive=True)
        return [f for f in files if not os.path.isdir(f)]

    def _get_out_path(self, filepath, to_folder, remove_ext) -> str:
        filename, relative_dir = self._get_filename_from_path(filepath, remove_ext)
        out_path = os.path.join(self.files_out_path, relative_dir)
        if to_folder:
            out_path = os.path.join(self.files_out_path, relative_dir, filename)
        return out_path

    def _get_filename_from_path(self, file_path, remove_ext) -> tuple[str]:
        relative_dir = os.path.dirname(file_path).replace(self.files_in_path, "").lstrip("/").lstrip("\\")
        filename = os.path.basename(file_path)

        if remove_ext:
            filename = filename.split(".")[0]

        return filename, relative_dir


"""
        Main entrypoint
"""
if __name__ == "__main__":
    try:
        comp = Component()
        # this triggers the run method by default and is controlled by the configuration.action parameter
        comp.execute_action()
    except UserException as exc:
        logging.exception(exc)
        exit(1)
    except Exception as exc:
        logging.exception(exc)
        exit(2)
