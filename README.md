# Project Name
Pop & Style Vision
# Overview
Pop & Style Vision is an OpenCV-based photo stylization tool that transforms ordinary images into artistic masterpieces. It highlights the main subject while muting or stylizing the background, applying selective color pops, edge outlines, and creative effects.

The final output is presented as a montage of 6 unique styles so you can compare and pick the best one.

# Features
> Automatic Subject Detection → Isolates the main subject using contour-based masking.

> Contrast Enhancement → Uses CLAHE (Contrast Limited Adaptive Histogram Equalization).

> Multiple Stylization Modes:

> Enhanced (CLAHE)

> Subject Pop (Gray Background)

> Edge Pop (Outline Overlay)

> Full Artistic Stylization (Smooth Subject + Blurred BG + Edges)

> Warm Pop (Red/Yellow Tones)

> Cool Pop (Blue Tone Map)

> High Contrast Pop

> Inverted Pop (Negative Effect)

# Tech Stack
Python 3

OpenCV – image processing & computer vision

NumPy – pixel & matrix operations

# Input & Output

Input: Single image (JPEG/PNG)

Output:stylized_result.jpg → Montage of all 8 styles

Displayed in a resizable OpenCV window

# Workflow
1.Load input image

2.Apply CLAHE enhancement

3.Detect subject mask (largest contour)

4.Generate multiple stylized variants

5.Arrange results in a montage grid

6.Save + display final image

# Example Applications
Social media filters & creative posts

Artistic photography edits

Educational demos of image processing

Hackathon projects showcasing OpenCV creativity
