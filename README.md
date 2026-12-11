# dia_data

This repository contains my analysis of the classic Nokia game **Diamond Rush**. All related assets, tools, and documentation are placed here.

---

## Folder Structure

### 1. **AuroraGT**  
   - This is the **Gameloft Sprite Export Tool**, used for exporting `.sprite` files to `.bsprite` files, this resource is from the Internet.

### 2. **bsprite**  
   - Includes **binary sprite file structures**, this resource is form the Internet.

### 3. **programs**  
   - Stores research-related code, including parsers, scripts, and tools for asset analysis.

### 4. **resources**  
   - Contains **extracted game assets** (images, sounds, maps, etc.).  
   - **If you only need the extracted resources, check this folder directly!**

---

## Remove sprite background color

Install Pillow and run the Python utility with an input folder and an output folder:

```bash
python3 -m pip install Pillow
python3 programs/remove_sprite_color.py resources/sprite resources/sprite_transparent
```

The script recursively converts exact `#ff00ff` pixels to fully transparent pixels in PNG files, preserving other colors, alpha values, filenames, and subfolder structure. Source files are unchanged; non-PNG files are ignored. Existing output PNG files are overwritten. The output folder must be outside the input folder.

---

Contributions (issues, pull requests) to expand the analysis are welcome!