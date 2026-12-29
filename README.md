# 3D Asset Checker

**A Blender Add-on for 3D Asset Validation**

3D Asset Checker is a Python-based Blender add-on designed to inspect selected 3D objects and identify common asset issues. It helps 3D artists review object naming, material assignments, object scale, and polygon counts through a simple interface inside Blender.

## Features

### 1. Object Name Validation
- Detects objects that still use default Blender names.
- Displays a warning when an object has a default name.

### 2. Material Validation
- Checks whether Mesh objects have assigned materials.
- Reports objects with missing materials.

### 3. Scale Validation
- Detects Mesh objects with non-default scale values.
- Provides an Apply Scale function to apply scale transformations to selected Mesh objects.

### 4. Polygon Counter
- Counts the number of polygons in each selected Mesh object.
- Calculates the total polygon count across selected objects.

### 5. Asset Report
- Displays the total number of selected objects.
- Displays the total polygon count.
- Displays the total number of detected issues.
- Lists detected issues by object name.

## Installation

1. Download or clone this repository.
2. Open Blender.
3. Navigate to **Edit → Preferences → Add-ons**.
4. Click **Install from Disk**.
5. Select `3D_Asset_Checker.py`.
6. Enable the add-on.

## How to Use

1. Open the 3D Viewport.
2. Press `N` to open the Sidebar.
3. Select the **Asset Checker** tab.
4. Select the objects you want to inspect.
5. Click **Check Asset** to run the validation.
6. Review the validation results.
7. Use **Asset Scale** to apply scale to selected Mesh objects when needed.

## Technical Details

| Component | Technology |
|---|---|
| Programming Language | Python |
| 3D Software | Blender |
| API | Blender Python API (`bpy`) |
| Interface | Blender Operator & Panel |
| Version | 1.0 |

## Project Structure

```text
3D-Asset-Checker/
├── 3D_Asset_Checker.py
├── README.md
└── screenshots/
```

## What I Learned

- Developing custom tools using the Blender Python API.
- Creating custom operators and panels.
- Inspecting and validating 3D object data.
- Managing selected objects and active objects.
- Applying object transformations through Python.
- Organizing validation results and displaying reports.

## Project Information

- **Developer:** Park
- **Version:** 1.0
- **Blender Compatibility:** Blender 4.0+
- **Status:** Completed