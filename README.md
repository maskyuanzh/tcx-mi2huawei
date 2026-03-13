# Mi-TCX-to-Huawei-Converter

Eng | [中文](README_zh.md)

When exporting TCX sports data from Mi Fitness (Zepp Life) and importing it directly into Huawei Health, it often fails due to Huawei's strict format validation (e.g., missing sport types, unsupported custom tags). 

This script automatically repairs TCX files exported from Mi Fitness, converting them into a clean, Garmin-standard format for seamless import into the Huawei Health app.

## Features
- Automatically fills in missing `<Activity>` sport types (defaults to `Running`).
- Automatically adds the mandatory `StartTime` attribute to `<Lap>` tags.
- Removes non-standard custom tags like `<Steps>` that are unsupported by the Huawei parser.
- Appends standard `<Intensity>` and `<TriggerMethod>` tags required by the Garmin TCX schema.
- Supports both single-file and batch-directory conversions.

## Requirements
- Python 3.6+
- Only built-in Python libraries are used. No external dependencies required.

## Usage

Download the script and run it in your terminal. There are two ways to use it:

### 1. Single File Conversion
Pass the path of a single `.tcx` file. The script will generate a compatible file with a `-hw` suffix in the same directory.

```bash
python converter.py a.tcx
```

**Output**: Generates `a-hw.tcx` in the same directory.

### 2. Batch Directory Conversion

Pass the path to a directory containing multiple TCX files. The script will create a new folder with a `-hw` suffix and save all the converted files there.

```bash
python converter.py my_running_data
```

**Output**: Generates a `my_running_data-hw/` directory containing all repaired TCX files.