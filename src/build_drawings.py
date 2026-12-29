#!/usr/bin/env python3

# 2026, DARC e. V., Matthias Jung (DL9MJ) and others.
import tempfile
import subprocess
import pathlib
import re

# pdftocairo emulates some PDF compositing operations with an SVG filter that
# pulls two groups of the same document into <feImage> elements and adds them
# with <feComposite operator="arithmetic" k2="1" k3="1">. Firefox does not
# support <feImage> references to elements, so such drawings stay empty there:
# https://bugzilla.mozilla.org/show_bug.cgi?id=455986
_FEIMAGE_FILTER = re.compile(
    r'<filter id="(?P<id>[\w-]+)"[^>]*>\s*'
    r'<feImage xlink:href="#(?P<source>[\w-]+)" result="source"[^>]*/>\s*'
    r'<feImage xlink:href="#(?P<destination>[\w-]+)" result="destination"[^>]*/>\s*'
    r'<feComposite in="source" in2="destination" operator="arithmetic" '
    r'k1="0" k2="1" k3="1" k4="0"[^>]*/>\s*'
    r'</filter>\s*')

_FILTERED_RECT = r'<g filter="url\(#{id}\)"(?P<attrs>[^>]*)>\s*<rect [^>]*/>\s*</g>'


def remove_feimage_filters(svg):
    """Replace pdftocairo's <feImage> compositing filters by plain SVG.

    The two groups are clipped by complementary masks, so adding them equals
    drawing one on top of the other, which every browser can render.
    """
    for match in _FEIMAGE_FILTER.finditer(svg):
        usage = re.compile(_FILTERED_RECT.format(id=re.escape(match["id"])))
        replacement = (f'<g\\g<attrs>>\n'
                       f'<use xlink:href="#{match["destination"]}"/>\n'
                       f'<use xlink:href="#{match["source"]}"/>\n'
                       f'</g>')
        svg, count = usage.subn(replacement, svg)
        if count:
            svg = svg.replace(match[0], "", 1)

    if "<feImage" in svg:
        print("Warning: SVG still contains <feImage>, it will not be shown in Firefox.")

    return svg


def build_drawing(id, width=9.0):

    # Create build directory:
    with tempfile.TemporaryDirectory(prefix="build_", dir="./") as tmp:
        build_path = pathlib.Path(tmp)

        # Read the LaTeX drawing file:
        drawings_path = pathlib.Path("contents/drawings")
        drawing = drawings_path / f"{id}.tex"
        if not drawing.is_file():
            print(f"Error: drawing file '{drawing}' not found.")
            return False
        with drawing.open("r", encoding="utf-8") as file:
            latex = file.read()
    
        # Workaround, if the picture contains a document class it should be ignored:
        if "\\begin{document}" in latex or "\\begin{table}" in latex:
            print(f"Error: drawing file '{drawing}' contains a document environment.")
            return False

        # Write the include file:
        img_path = build_path / "img"
        img_path.mkdir(parents=True, exist_ok=True)
        with (img_path / f"{id}include.tex").open("w") as file:
            file.write(latex)

        # Write the auxiliary LaTeX file:
        aux_file = build_path / f"{id}.tex"
        
        with aux_file.open("w", encoding="utf-8") as file:
            file.write(f"\\documentclass{{FiftyOhm}}\\DARCimageOnly{{{width}cm}}{{{id}include}}")

        # Symlink photos, so LaTeX can access these assets to render into graphics.
        photos_path = pathlib.Path("../contents/photos")

        foto_link = build_path / "foto"
        foto_link.symlink_to(photos_path)

        foto_link2 = build_path / "img/foto"
        foto_link2.symlink_to(photos_path)

        # Build the picture:
        subprocess.run(f"latexmk -lualatex {aux_file}",
                       shell=True, check=True, stdin=subprocess.DEVNULL)
        
        # Convert the PDF to SVG and store it in the drawings folder:
        subprocess.run(f"pdftocairo -svg {build_path}/{id}.pdf - > {drawings_path}/{id}.svg",
                       shell=True, check=True, stdin=subprocess.DEVNULL)

        # Make the SVG work in Firefox:
        svg_file = drawings_path / f"{id}.svg"
        svg = svg_file.read_text(encoding="utf-8")
        svg_file.write_text(remove_feimage_filters(svg), encoding="utf-8", newline="\n")

        return True

if __name__ == "__main__":

    # One may want to pass the drawing number and the size as arguments.
    
    print("Build SVG from LaTeX")
    print("Please type number of drawing:")
    
    id = int(input())
    
    print("Please type size of drawing (default 9):")
    
    if (width_str := input()) != "":
        width = float(width_str)
    else:
        width = 9.0
    
    print(f"Building picture {id}. This might take a while ...")
    if not build_drawing(id, width):
        print("Build failed.")
