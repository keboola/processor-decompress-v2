Simple processor decompressing archives in the `data/in/files` and storing results in `data/out/files`.
It combines functionality of the old `keboola.processor-decompress` and `kds-team.processor-unzip`.

### Supported file formats:
- .7z
- .tar.bz2
- .tbz2
- .gz
- .tar.gz
- .tgz
- .tar
- .tar.xz
- .txz
- .zip
- .deflate
- .zlib
- .snappy

**Table of contents:**

[TOC]

# Configuration

### Sample configuration

```json
{
    "definition": {
        "component": "keboola.processor-decompress-v2"
    },
    "parameters": {
        // parameters are described below
    }
}
```
### Parameters
- **extract_to_folder** - boolean to indicate if zipped folders should be extracted to folders within `data/out/files`
  or if files within the zipped folder should be added directly to the `data/out/files`. Default is True
- **graceful** - boolean to continue in processors run if it encounters file that couldn't be decompressed
 or unsupported file format. Default is False
- **compression_type** - string to select which file format to expect for decompression.
Processor is doing it automatically but if this parameter is setuped, the processor will consider it first
- **zlib_window_size** - int for determining of wbits value for decompression of zlib/deflate files.
Default is 15 for zlib and -15 deflate.
- **password_7z** - string with password for 7z archives. Default is None
- **remove_ext** - when extract_to_folder is selected, by this parameter you can select if the file extesion
 will be part of the folder name in the output. Default is False
