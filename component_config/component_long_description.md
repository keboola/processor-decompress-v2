Simple processor unzipping files in the `data/in/files` and storing results in `data/out/files`.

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
    "parameters": {}
}
```
### Parameters
- **extract_to_folder** - boolean to indicate if zipped folders should be extracted to folders within `data/out/files`
  or if files within the zipped folder should be added directly to the `data/out/files`
- **graceful** - boolean to continue in processors run if it encounters file that couldn't be decompressed.
- ****